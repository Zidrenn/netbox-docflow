"""Database integration tests; run only with Django's isolated test runner."""

from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.contrib.contenttypes.models import ContentType
from django.core.exceptions import PermissionDenied, ValidationError
from django.http import QueryDict
from django.test import TestCase
from ipam.models import VLAN, Prefix, VLANGroup
from users.models import ObjectPermission

from netbox_docflow.creation import prepare_prefix_creation, save_validated_prefix


class NativeCreationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.admin = User.objects.create_user(username="docflow-test-admin", is_superuser=True)
        cls.denied = User.objects.create_user(username="docflow-test-denied")
        cls.constrained = User.objects.create_user(username="docflow-test-constrained")
        permission = ObjectPermission.objects.create(
            name="DocFlow test prefix add",
            actions=["add"],
            constraints={"description": "Allowed"},
        )
        permission.object_types.add(ContentType.objects.get_for_model(Prefix))
        cls.constrained.object_permissions.add(permission)

    def form(self, user, prefix="192.0.2.0/24", description="Allowed"):
        data = QueryDict("", mutable=True)
        data.update({"prefix": prefix, "status": "active", "description": description})
        return prepare_prefix_creation(user, data)

    def test_native_creation(self):
        obj = save_validated_prefix(self.form(self.admin), self.admin)
        obj.refresh_from_db()
        self.assertEqual(str(obj.prefix), "192.0.2.0/24")
        self.assertEqual(obj.description, "Allowed")

    def test_missing_add_permission(self):
        before = Prefix.objects.count()
        with self.assertRaises(PermissionDenied):
            self.form(self.denied)
        self.assertEqual(Prefix.objects.count(), before)

    def test_constrained_creation_allowed(self):
        obj = save_validated_prefix(self.form(self.constrained), self.constrained)
        self.assertTrue(Prefix.objects.filter(pk=obj.pk).exists())

    def test_constrained_creation_rollback(self):
        before = Prefix.objects.count()
        with self.assertRaises(PermissionDenied):
            save_validated_prefix(self.form(self.constrained, description="Denied"), self.constrained)
        self.assertEqual(Prefix.objects.count(), before)

    def test_invalid_cidr(self):
        before = Prefix.objects.count()
        with self.assertRaises(ValidationError):
            save_validated_prefix(self.form(self.admin, prefix="192.0.2.1/24"), self.admin)
        self.assertEqual(Prefix.objects.count(), before)

    def test_preview_save_guard(self):
        before = Prefix.objects.count()
        with self.assertRaises(NotImplementedError):
            self.form(self.admin).save()
        self.assertEqual(Prefix.objects.count(), before)

    def combined_form(self):
        group = VLANGroup.objects.create(name="DocFlow test group", slug="docflow-test-group")
        data = QueryDict("", mutable=True)
        data.update(
            {
                "prefix": "198.51.100.0/24",
                "status": "active",
                "vlan_group": str(group.pk),
                "create_vlan": "on",
                "new_vlan-vid": "300",
                "new_vlan-name": "DocFlow test VLAN",
                "new_vlan-status": "active",
            }
        )
        return prepare_prefix_creation(self.admin, data), group

    def test_combined_vlan_creation(self):
        form, group = self.combined_form()
        self.assertTrue(form.is_valid(), form.errors)
        self.assertFalse(VLAN.objects.filter(group=group, vid=300).exists())
        obj = save_validated_prefix(form, self.admin)
        obj.refresh_from_db()
        self.assertEqual(obj.vlan.group_id, group.pk)
        self.assertEqual(obj.vlan.vid, 300)

    def test_combined_creation_rollback(self):
        form, group = self.combined_form()
        self.assertTrue(form.is_valid(), form.errors)
        before = Prefix.objects.count()
        with (
            patch("netbox_docflow.creation.PrefixForm.save", side_effect=ValidationError("Forced failure")),
            self.assertRaises(ValidationError),
        ):
            save_validated_prefix(form, self.admin)
        self.assertFalse(VLAN.objects.filter(group=group, vid=300).exists())
        self.assertEqual(Prefix.objects.count(), before)

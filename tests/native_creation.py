"""Database integration tests; run only with Django's isolated test runner."""

from django.contrib.auth import get_user_model
from django.contrib.contenttypes.models import ContentType
from django.core.exceptions import PermissionDenied, ValidationError
from django.http import QueryDict
from django.test import TestCase
from ipam.models import Prefix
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
            name="DocFlow test prefix add", actions=["add"],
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

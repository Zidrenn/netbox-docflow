"""Native Prefix creation primitives."""

from django.utils.translation import gettext as _

from django.core.exceptions import PermissionDenied, ValidationError
from django.db import router, transaction
from ipam.forms import PrefixForm
from ipam.models import Prefix, VLAN, VLANGroup

from .forms import NetworkDocumentationPreviewForm


class CreationValidationError(ValidationError):
    """Identify a failed object validation without exposing native details."""

    def __init__(self, object_type, message):
        self.object_type = object_type
        super().__init__(message)


def validate_creation_object(instance, object_type, message):
    """Preserve native validation and classify its failure safely."""
    try:
        instance.full_clean()
    except ValidationError as exc:
        raise CreationValidationError(object_type, message) from exc


def prepare_prefix_creation(user, submitted):
    """Build a fresh permission-filtered native form from submitted data."""
    if not user.has_perm("ipam.add_prefix"):
        raise PermissionDenied(_("Prefix creation is not permitted."))
    return NetworkDocumentationPreviewForm(user=user, submitted=submitted, validate=True)


def save_validated_prefix(form, user):
    """Save a validated new Prefix using native NetBox persistence.

    The caller must enforce review identity, acknowledgement, replay protection,
    current authorization and concurrency safeguards before exposing execution.
    Durable replay and concurrency protection remain outstanding.
    """
    if not user.has_perm("ipam.add_prefix"):
        raise PermissionDenied(_("Prefix creation is not permitted."))
    if type(form) is not NetworkDocumentationPreviewForm or form.instance.pk is not None:
        raise ValidationError(_("A new Prefix form is required."))
    using = router.db_for_write(Prefix)
    with transaction.atomic(using=using):
        if not form.is_valid():
            raise CreationValidationError("prefix", _("Prefix validation failed."))
        form.instance._changelog_message = form.cleaned_data.get("changelog_message", "")
        if form.cleaned_data.get("create_vlan"):
            vlan_form = form.vlan_form
            if not user.has_perm("ipam.add_vlan"):
                raise PermissionDenied(_("VLAN creation is not permitted."))
            if vlan_form is None or not vlan_form.is_valid():
                raise CreationValidationError("vlan", _("VLAN validation failed."))
            if router.db_for_write(VLAN) != using:
                raise ValidationError(_("Combined creation requires a shared database."))
            if form.cleaned_data.get("create_group"):
                group_form = form.group_form
                if not user.has_perm("ipam.add_vlangroup"):
                    raise PermissionDenied(_("VLAN Group creation is not permitted."))
                if group_form is None or not group_form.is_valid():
                    raise CreationValidationError("vlan_group", _("VLAN Group validation failed."))
                if router.db_for_write(VLANGroup) != using:
                    raise ValidationError(_("Combined creation requires a shared database."))
                group_form.instance._changelog_message = group_form.cleaned_data.get("changelog_message", "")
                group = group_form.save()
                if not VLANGroup.objects.using(using).restrict(user, "add").filter(pk=group.pk).exists():
                    raise PermissionDenied(_("VLAN Group creation is not permitted."))
                vlan_form.instance.group = group
                validate_creation_object(
                    vlan_form.instance,
                    "vlan",
                    _("VLAN validation failed."),
                )
            vlan_form.instance._changelog_message = vlan_form.cleaned_data.get("changelog_message", "")
            vlan = vlan_form.save()
            if not VLAN.objects.using(using).restrict(user, "add").filter(pk=vlan.pk).exists():
                raise PermissionDenied(_("VLAN creation is not permitted."))
            form.instance.vlan = vlan
            validate_creation_object(
                form.instance,
                "prefix",
                _("Prefix validation failed."),
            )
        # Invoke native form persistence explicitly, leaving the public preview
        # form's save guard unchanged.
        obj = PrefixForm.save(form)
        if not Prefix.objects.using(using).restrict(user, "add").filter(pk=obj.pk).exists():
            raise PermissionDenied(_("Prefix creation is not permitted."))
        return obj

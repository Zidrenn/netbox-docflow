"""Native Prefix creation primitives."""

from django.core.exceptions import PermissionDenied, ValidationError
from django.db import router, transaction
from ipam.forms import PrefixForm
from ipam.models import Prefix, VLAN

from .forms import NetworkDocumentationPreviewForm


def prepare_prefix_creation(user, submitted):
    """Build a fresh permission-filtered native form from submitted data."""
    if not user.has_perm("ipam.add_prefix"):
        raise PermissionDenied("Prefix creation is not permitted.")
    return NetworkDocumentationPreviewForm(user=user, submitted=submitted, validate=True)


def save_validated_prefix(form, user):
    """Save a validated new Prefix using native NetBox persistence.

    The caller must enforce review identity, acknowledgement, replay protection,
    current authorization and concurrency safeguards before exposing execution.
    Durable replay and concurrency protection remain outstanding.
    """
    if not user.has_perm("ipam.add_prefix"):
        raise PermissionDenied("Prefix creation is not permitted.")
    if type(form) is not NetworkDocumentationPreviewForm or form.instance.pk is not None:
        raise ValidationError("A new Prefix form is required.")
    using = router.db_for_write(Prefix)
    with transaction.atomic(using=using):
        if not form.is_valid():
            raise ValidationError("Prefix validation failed.")
        form.instance._changelog_message = form.cleaned_data.get("changelog_message", "")
        if form.cleaned_data.get("create_vlan"):
            vlan_form = form.vlan_form
            if not user.has_perm("ipam.add_vlan") or vlan_form is None or not vlan_form.is_valid():
                raise PermissionDenied("VLAN creation is not permitted.")
            if router.db_for_write(VLAN) != using:
                raise ValidationError("Combined creation requires a shared database.")
            vlan_form.instance._changelog_message = vlan_form.cleaned_data.get("changelog_message", "")
            vlan = vlan_form.save()
            if not VLAN.objects.using(using).restrict(user, "add").filter(pk=vlan.pk).exists():
                raise PermissionDenied("VLAN creation is not permitted.")
            form.instance.vlan = vlan
            form.instance.full_clean()
        # Invoke native form persistence explicitly, leaving the public preview
        # form's save guard unchanged.
        obj = PrefixForm.save(form)
        if not Prefix.objects.using(using).restrict(user, "add").filter(pk=obj.pk).exists():
            raise PermissionDenied("Prefix creation is not permitted.")
        return obj

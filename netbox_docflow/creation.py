"""Native Prefix creation primitives; not connected to any request handler.

Execution remains disabled pending replay protection, current review
revalidation, concurrency, audit and isolated database validation.
"""

from django.core.exceptions import PermissionDenied, ValidationError
from django.db import router, transaction
from ipam.forms import PrefixForm
from ipam.models import Prefix

from .forms import NetworkDocumentationPreviewForm


def prepare_prefix_creation(user, submitted):
    """Build a fresh permission-filtered native form from submitted data."""
    if not user.has_perm("ipam.add_prefix"):
        raise PermissionDenied("Prefix creation is not permitted.")
    return NetworkDocumentationPreviewForm(user=user, submitted=submitted, validate=True)


def save_validated_prefix(form, user):
    """Native save primitive for future isolated integration tests only.

    The caller must enforce review identity, acknowledgement, replay protection,
    current authorization and concurrency safeguards before exposing execution.
    This function is deliberately not called by any view.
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
        # Invoke native form persistence explicitly, leaving the public preview
        # form's save guard unchanged.
        obj = PrefixForm.save(form)
        if not Prefix.objects.using(using).restrict(user, "add").filter(pk=obj.pk).exists():
            raise PermissionDenied("Prefix creation is not permitted.")
        return obj

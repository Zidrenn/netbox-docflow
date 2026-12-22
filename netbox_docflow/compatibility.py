"""Temporary compatibility between native NetBox scope form implementations."""

from django.contrib.contenttypes.models import ContentType


def uses_combined_scope(fields):
    """Detect the native combined scope field."""
    return "scope_type" not in fields and hasattr(
        fields["scope"], "content_type_field"
    )


def scope_input_names(fields):
    """Return the native submitted scope input names."""
    if uses_combined_scope(fields):
        return "scope_content_type", "scope_object_id"

    return "scope_type", "scope"


def scope_type_field(fields):
    """Return the native content type selection field."""
    if uses_combined_scope(fields):
        return fields["scope"].content_type_field

    return fields["scope_type"]


def cleaned_scope_identity(form):
    """Return the scope identity from native validated form values."""
    scope = form.cleaned_data.get("scope")

    if uses_combined_scope(form.fields):
        scope_type = (
            ContentType.objects.get_for_model(scope)
            if scope is not None
            else None
        )
    else:
        scope_type = form.cleaned_data.get("scope_type")

    return (
        getattr(scope_type, "pk", None),
        getattr(scope, "pk", None),
    )


def restrict_scope_object(scope, user):
    """Resolve a scope object through native NetBox view permissions."""
    if scope is None:
        return None

    queryset = type(scope).objects.all()
    if not hasattr(queryset, "restrict"):
        return None

    return queryset.restrict(user, "view").filter(pk=scope.pk).first()

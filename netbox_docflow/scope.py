"""Native NetBox scope helpers."""

from django.contrib.contenttypes.models import ContentType


def cleaned_scope_identity(form):
    """Return the identity of the validated native scope."""
    scope = form.cleaned_data.get("scope")

    if scope is None:
        return None, None

    return ContentType.objects.get_for_model(scope).pk, scope.pk


def restrict_scope_object(scope, user):
    """Resolve a scope object through native NetBox view permissions."""
    if scope is None:
        return None

    queryset = type(scope).objects.all()
    if not hasattr(queryset, "restrict"):
        return None

    return queryset.restrict(user, "view").filter(pk=scope.pk).first()

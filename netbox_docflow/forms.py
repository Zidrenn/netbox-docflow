"""Native prefix fields for a non-persistent input preview."""

from django import forms
from ipam.forms import PrefixForm
from ipam.models import VLAN, VLANGroup
from utilities.forms import restrict_form_fields
from .validation import strict_cidr


class NetworkDocumentationPreviewForm(PrefixForm):
    """Reuse NetBox fields without offering any persistence path."""

    vlan_group = forms.ModelChoiceField(queryset=VLANGroup.objects.none(), required=False, label="VLAN Group")
    vlan_vid = forms.IntegerField(required=False, min_value=1, max_value=4094, label="VLAN ID")

    def __init__(self, *, user, submitted=None, validate=False):
        self.user = user
        initial = {}
        self.invalid_scope_type = False
        # Scope type must be a permitted native scope type before ScopedForm
        # resolves its model. Never resolve an arbitrary submitted content type.
        if submitted is not None:
            raw_scope = submitted.get("scope_type", "")
            if raw_scope.isascii() and raw_scope.isdecimal() and len(raw_scope) <= 10:
                scope_type = self.base_fields["scope_type"].queryset.filter(
                    pk=int(raw_scope), app_label="dcim"
                ).first()
                if scope_type:
                    initial["scope_type"] = scope_type.pk
            if raw_scope and "scope_type" not in initial:
                self.invalid_scope_type = True
                submitted = submitted.copy()
                submitted["scope_type"] = ""

        super().__init__(data=submitted if validate else None, initial=initial)
        self.fields.pop("vlan", None)
        restrict_form_fields(self, user)
        self.fields["vlan_group"].queryset = VLANGroup.objects.restrict(user, "view")
        # Ordinary select for this first increment; server validates exact scope.
        scope_type_id = initial.get("scope_type")
        scope_id = submitted.get("scope") if submitted is not None else None
        if scope_type_id and scope_id and scope_id.isascii() and scope_id.isdecimal() and len(scope_id) <= 18:
            self.fields["vlan_group"].queryset = self.fields["vlan_group"].queryset.filter(scope_type_id=scope_type_id, scope_id=int(scope_id))
        elif not scope_type_id and not scope_id:
            self.fields["vlan_group"].queryset = self.fields["vlan_group"].queryset.filter(scope_type__isnull=True, scope_id__isnull=True)
        else:
            self.fields["vlan_group"].queryset = self.fields["vlan_group"].queryset.none()

        for name, field in self.fields.items():
            if name != "scope_type" and hasattr(field, "queryset"):
                if not hasattr(field.queryset, "restrict"):
                    field.queryset = field.queryset.none()
            # This preview must not offer related-object creation.
            if hasattr(field, "quick_add"):
                field.quick_add = False
            if hasattr(field.widget, "quick_add_context"):
                field.widget.quick_add_context = None

        # Use a non-writing POST for scope refresh instead of putting inputs
        # (including custom fields) in the URL.
        widget = self.fields["scope_type"].widget
        widget.attrs.pop("hx-get", None)
        widget.attrs["hx-post"] = "."
        widget.attrs["hx-include"] = "#form_fields"
        widget.attrs["hx-target"] = "#form_fields"

        if submitted is not None and not validate:
            for name, field in self.fields.items():
                if name == "scope_type" or field.disabled or name not in submitted and not isinstance(field, forms.BooleanField):
                    continue
                value = field.widget.value_from_datadict(submitted, {}, name)
                # Keep only permitted object selections in the redisplay.
                if hasattr(field, "queryset"):
                    try:
                        value = field.clean(value)
                    except (forms.ValidationError, ValueError, TypeError):
                        continue
                    if isinstance(field, forms.ModelMultipleChoiceField):
                        value = [field.prepare_value(obj) for obj in value]
                    elif value is not None:
                        value = field.prepare_value(value)
                self.initial[name] = value

    def clean_prefix(self):
        try:
            strict_cidr(self.data.get("prefix", ""))
        except ValueError as exc:
            raise forms.ValidationError(str(exc)) from exc
        return self.cleaned_data["prefix"]

    def clean(self):
        super().clean()
        if self.invalid_scope_type or (
            self.data.get("scope") and (
                not self.cleaned_data.get("scope_type") or self.fields["scope"].disabled
            )
        ):
            self.add_error("scope_type", "Select a valid scope type.")
        group = self.cleaned_data.get("vlan_group")
        vid = self.cleaned_data.get("vlan_vid")
        if bool(group) != (vid is not None):
            self.add_error("vlan_vid", "Select an explicit VLAN Group and enter a VLAN ID, or leave both empty.")
        elif group and vid is not None:
            scope = self.cleaned_data.get("scope")
            scope_type = self.cleaned_data.get("scope_type")
            if group.scope_type_id != getattr(scope_type, "pk", None) or group.scope_id != getattr(scope, "pk", None):
                self.add_error("vlan_group", "Select a VLAN Group matching the exact Prefix scope.")
            else:
                vlan = VLAN.objects.restrict(self.user, "view").filter(group=group, vid=vid).first()
                if vlan is None:
                    self.add_error("vlan_vid", "No accessible VLAN matches this group and ID. New VLAN creation is not yet available.")
                else:
                    self.instance.vlan = vlan
        return self.cleaned_data

    def save(self, *args, **kwargs):
        raise NotImplementedError("This interface cannot persist objects.")

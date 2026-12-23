"""Native prefix fields for a non-persistent input preview."""

from django.utils.translation import gettext_lazy as _

from django import forms
from ipam.forms import PrefixForm, VLANForm, VLANGroupForm
from ipam.models import VLAN, VLANGroup
from utilities.forms import restrict_form_fields
from utilities.forms.fields import DynamicModelChoiceField

from .compatibility import (
    cleaned_scope_identity,
    restrict_scope_object,
    scope_input_names,
    scope_type_field,
    uses_combined_scope,
)


class NetworkDocumentationPreviewForm(PrefixForm):
    """Reuse NetBox fields without offering any persistence path."""

    vlan_group = forms.ModelChoiceField(queryset=VLANGroup.objects.none(), required=False, label=_("VLAN Group"))
    create_group = forms.BooleanField(required=False, label=_("Create new VLAN Group"))
    create_vlan = forms.BooleanField(required=False, label=_("Create new VLAN"))
    vlan_vid = DynamicModelChoiceField(queryset=VLAN.objects.none(), required=False, label=_("VLAN ID"), context={"description": "description"})

    def __init__(self, *, user, submitted=None, validate=False):
        self.user = user
        initial = {}
        self.combined_scope = uses_combined_scope(self.base_fields)
        type_input, object_input = scope_input_names(self.base_fields)
        self.invalid_scope_type = False
        self.invalid_scope_type_value = None
        self.invalid_scope_object = False
        self.invalid_scope_object_value = None
        # Scope type must be a permitted native scope type before ScopedForm
        # resolves its model. Never resolve an arbitrary submitted content type.
        if submitted is not None:
            raw_scope = submitted.get(type_input, "")
            if raw_scope.isascii() and raw_scope.isdecimal() and len(raw_scope) <= 10:
                scope_type = scope_type_field(self.base_fields).queryset.filter(
                    pk=int(raw_scope), app_label="dcim"
                ).first()
                if scope_type:
                    initial[type_input] = scope_type.pk
            if raw_scope and type_input not in initial:
                self.invalid_scope_type = True
                self.invalid_scope_type_value = raw_scope
                submitted = submitted.copy()
                submitted[type_input] = ""

        if self.combined_scope and submitted is not None:
            raw_object = submitted.get(object_input, "")
            if (
                type_input in initial
                and raw_object.isascii()
                and raw_object.isdecimal()
                and len(raw_object) <= 18
            ):
                initial[object_input] = raw_object
            else:
                initial[object_input] = None
                if raw_object:
                    self.invalid_scope_object = True
                    self.invalid_scope_object_value = raw_object
                    submitted = submitted.copy()
                    submitted[object_input] = ""

        super().__init__(data=submitted if validate else None, initial=initial)
        self.fields.pop("vlan", None)
        restrict_form_fields(self, user)
        self.fields["vlan_group"].queryset = VLANGroup.objects.restrict(user, "view")
        permitted_scope = None
        # Populate only groups in the exact, permitted scope.
        scope_type_id = initial.get(type_input)
        scope_id = submitted.get(object_input) if submitted is not None else None
        if scope_type_id and scope_id and scope_id.isascii() and scope_id.isdecimal() and len(scope_id) <= 18:
            try:
                scope_field = self.fields["scope"]
                if self.combined_scope:
                    permitted_scope = scope_field.clean(
                        [str(scope_type_id), scope_id]
                    )
                else:
                    permitted_scope = scope_field.clean(scope_id)

                permitted_scope = restrict_scope_object(permitted_scope, user)
            except (forms.ValidationError, ValueError, TypeError):
                permitted_scope = None
            self.fields["vlan_group"].queryset = self.fields["vlan_group"].queryset.filter(scope_type_id=scope_type_id, scope_id=permitted_scope.pk) if permitted_scope is not None else VLANGroup.objects.none()
        elif not scope_type_id and not scope_id and not self.invalid_scope_type and not self.invalid_scope_object:
            self.fields["vlan_group"].queryset = self.fields["vlan_group"].queryset.filter(scope_type__isnull=True, scope_id__isnull=True)
        else:
            self.fields["vlan_group"].queryset = self.fields["vlan_group"].queryset.none()

        if self.combined_scope and not validate:
            self.initial[object_input] = (
                permitted_scope.pk if permitted_scope is not None else None
            )
            self.initial["scope"] = [
                scope_type_id,
                self.initial[object_input],
            ]

        self.group_form = None
        self.fields["create_group"].disabled = not user.has_perm("ipam.add_vlangroup") or not user.has_perm("ipam.add_vlan") or self.invalid_scope_type or self.invalid_scope_object or bool(scope_type_id) != bool(scope_id) or (bool(scope_type_id) and permitted_scope is None)
        creating_group = submitted is not None and self.fields["create_group"].widget.value_from_datadict(submitted, {}, "create_group")
        if creating_group and not self.fields["create_group"].disabled:
            self.fields["vlan_group"].disabled = True
            self.group_form = build_group_form(user, submitted, scope_type_id, permitted_scope, validate)
        raw_group = submitted.get("vlan_group") if submitted is not None else None
        try:
            selected_group = self.fields["vlan_group"].clean(raw_group) if self.group_form is None else None
        except (forms.ValidationError, ValueError, TypeError):
            selected_group = None
        vlan_field = self.fields["vlan_vid"]
        vlan_field.queryset = VLAN.objects.none()
        if selected_group is not None:
            vlan_field.queryset = VLAN.objects.restrict(user, "view").filter(group=selected_group).order_by("vid", "pk")
            vlan_field.widget.add_query_params({"group_id": selected_group.pk, "ordering": "vid"})
        else:
            vlan_field.disabled = True
            vlan_field.widget.add_query_params({"id": 0})

        for name, field in self.fields.items():
            if name != "scope_type" and hasattr(field, "queryset"):
                if not hasattr(field.queryset, "restrict"):
                    field.queryset = field.queryset.none()
            # This preview must not offer related-object creation.
            if hasattr(field, "quick_add"):
                field.quick_add = False
            if hasattr(field.widget, "quick_add_context"):
                field.widget.quick_add_context = None

        # Preserve the native Scope type swap while using POST
        # to keep submitted form values out of the URL.
        scope_field = self.fields["scope"]
        type_widget = scope_field.content_type_field.widget

        type_widget.attrs.pop("hx-get", None)
        type_widget.attrs.update({
            "hx-post": ".",
            "hx-vals": '{"_refresh_vlan": "scope_type"}',
            "hx-sync": "closest form:replace",
        })

        # Refresh only the DocFlow VLAN workflow when its
        # dependent selections change.
        refresh_widgets = {
            "scope": scope_field.object_field.widget,
            **{
                name: self.fields[name].widget
                for name in ("vlan_group", "create_vlan", "create_group")
            },
        }

        for name, widget in refresh_widgets.items():
            widget.attrs.pop("hx-get", None)
            widget.attrs.pop("hx-select", None)
            widget.attrs.update({
                "hx-post": ".",
                "hx-include": "#form_fields",
                "hx-target": "#docflow_vlan_fields",
                "hx-swap": "innerHTML",
                "hx-trigger": "change",
                "hx-vals": '{"_refresh_vlan": "' + name + '"}',
                "hx-sync": "closest form:replace",
            })

        self.vlan_form = None
        self.fields["create_vlan"].disabled = not user.has_perm("ipam.add_vlan") or (selected_group is None and self.group_form is None)
        creating_vlan = submitted is not None and self.fields["create_vlan"].widget.value_from_datadict(submitted, {}, "create_vlan")
        if self.group_form is not None:
            self.fields["create_vlan"].disabled = True
            self.initial["create_vlan"] = True
            creating_vlan = True
        if creating_vlan and (not self.fields["create_vlan"].disabled or self.group_form is not None):
            self.fields["vlan_vid"].disabled = True
            self.vlan_form = build_vlan_form(user, submitted, selected_group, validate)
        if submitted is not None and not validate:
            for name, field in self.fields.items():
                if (
                    name == "scope_type"
                    or (self.combined_scope and name == "scope")
                    or field.disabled
                    or field.widget.value_omitted_from_data(submitted, {}, name)
                ):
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

    @property
    def docflow_required_custom_fields(self):
        return any(
            self.fields[name].required
            for names in self.custom_field_groups.values()
            for name in names
            if name in self.fields
        )

    @property
    def docflow_custom_field_errors(self):
        return any(
            name in self.errors
            for names in self.custom_field_groups.values()
            for name in names
            if name in self.fields
        )

    def clean(self):
        super().clean()
        type_input, object_input = scope_input_names(self.fields)
        error_field = "scope" if self.combined_scope else "scope_type"

        if self.invalid_scope_type:
            if not self.has_error(error_field):
                self.add_error(
                    error_field,
                    forms.ValidationError(
                        scope_type_field(self.fields).error_messages["invalid_choice"],
                        code="invalid_choice",
                        params={"value": self.invalid_scope_type_value},
                    ),
                )
        elif (
            not self.combined_scope
            and self.data.get(object_input)
            and not self.cleaned_data.get("scope_type")
            and not self.has_error(error_field)
        ):
            self.add_error(
                error_field,
                _("Cannot set scope_id without scope_type."),
            )

        if self.invalid_scope_object and not self.has_error("scope"):
            self.add_error(
                "scope",
                forms.ValidationError(
                    self.fields["scope"].object_field.error_messages["invalid_choice"],
                    code="invalid_choice",
                    params={"value": self.invalid_scope_object_value},
                ),
            )

        scope = self.cleaned_data.get("scope")
        if scope is not None and restrict_scope_object(scope, self.user) is None:
            self.add_error("scope", _("No permission"))

        group = self.cleaned_data.get("vlan_group")
        vlan = self.cleaned_data.get("vlan_vid")
        scope_type_id, scope_id = cleaned_scope_identity(self)

        if self.data.get("create_group") and not self.cleaned_data.get("create_group"):
            if (
                not self.user.has_perm("ipam.add_vlangroup")
                or not self.user.has_perm("ipam.add_vlan")
            ):
                self.add_error("create_group", _("No permission"))
            elif not any(self.has_error(name) for name in ("scope_type", "scope")):
                self.add_error(
                    "create_group",
                    _("New VLAN Group creation is not permitted in this scope."),
                )

        elif self.cleaned_data.get("create_group"):
            if self.data.get("vlan_group") or self.data.get("vlan_vid"):
                self.add_error("create_group", _("Choose either a new group or an existing group."))
            elif self.group_form is None:
                self.add_error("create_group", _("Review the new VLAN Group fields."))
            else:
                self.group_form.is_valid()
                group_instance = self.group_form.instance

                if (
                    group_instance.scope_type_id != scope_type_id
                    or group_instance.scope_id != scope_id
                ):
                    self.add_error("create_group", _("New group must match the exact Prefix scope."))

                if self.vlan_form is None:
                    self.add_error("create_group", _("Review the new VLAN fields."))
                else:
                    self.vlan_form.is_valid()
                    self.validate_new_vlan_range()

        elif self.data.get("create_vlan") and not self.cleaned_data.get("create_vlan"):
            if not self.user.has_perm("ipam.add_vlan"):
                self.add_error("create_vlan", _("No permission"))
            elif not self.has_error("vlan_group"):
                self.add_error("vlan_group", _("This field is required."))

        elif self.cleaned_data.get("create_vlan"):
            if self.data.get("vlan_vid"):
                self.add_error("vlan_vid", _("Choose either an existing VLAN or a new VLAN."))
            if not group:
                if not self.has_error("vlan_group"):
                    self.add_error("vlan_group", _("This field is required."))
            elif self.vlan_form is None:
                self.add_error("create_vlan", _("Review the new VLAN fields."))
            elif (
                group.scope_type_id != scope_type_id
                or group.scope_id != scope_id
            ):
                self.add_error("vlan_group", _("Select a VLAN Group matching the exact Prefix scope."))

        elif not any(self.has_error(name) for name in ("vlan_group", "vlan_vid")):
            if group and vlan is None:
                self.add_error("vlan_vid", _("This field is required."))
            elif vlan is not None and not group:
                self.add_error("vlan_group", _("This field is required."))
            elif group and vlan is not None:
                if (
                    group.scope_type_id != scope_type_id
                    or group.scope_id != scope_id
                ):
                    self.add_error("vlan_group", _("Select a VLAN Group matching the exact Prefix scope."))
                elif vlan.group_id != group.pk:
                    self.add_error(
                        "vlan_vid",
                        forms.ValidationError(
                            self.fields["vlan_vid"].error_messages["invalid_choice"],
                            code="invalid_choice",
                            params={"value": vlan.pk},
                        ),
                    )
                else:
                    self.instance.vlan = vlan

        return self.cleaned_data

    def validate_new_vlan_range(self):
        """Validate the VLAN ID independently of unrelated form errors."""
        ranges = self.group_form.cleaned_data.get("vid_ranges")
        vid = self.vlan_form.cleaned_data.get("vid")

        if not ranges or vid is None:
            return

        group_name = self.group_form.cleaned_data.get("name") or str(_("New VLAN Group"))

        # Only evaluate the relationship when the ranges are valid.
        # Native model validation remains authoritative for persistence.
        if self.group_form.has_error("vid_ranges"):
            return

        if not any(vid in interval for interval in ranges):
            from utilities.data import ranges_to_string

            self.vlan_form.add_error(
                "vid",
                forms.ValidationError(
                    _("VID must be in ranges {ranges} for VLANs in group {group}").format(
                        ranges=ranges_to_string(ranges),
                        group=group_name,
                    )
                ),
            )

    def save(self, *args, **kwargs):
        raise NotImplementedError("This interface cannot persist objects.")


def build_vlan_form(user, submitted, group, validate):
    """Use a separate native VLAN form with independent values and custom fields."""
    initial = {"group": group.pk if group else None, "site": None}
    # Suggest shared native attributes only on first opening, never overwrite edits.
    opened = "new_vlan-vid" not in submitted
    if opened:
        initial.update({name: submitted.get(name) or None for name in ("role", "tenant_group", "tenant")})
    form = VLANForm(data=submitted if validate else None, prefix="new_vlan", initial=initial)
    restrict_form_fields(form, user)
    form.fields["group"].queryset = VLANGroup.objects.restrict(user, "view").filter(pk=group.pk) if group else VLANGroup.objects.none()
    form.fields["group"].disabled = True
    form.fields["site"].disabled = True
    for name, field in form.fields.items():
        if hasattr(field, "queryset") and not hasattr(field.queryset, "restrict"):
            field.queryset = field.queryset.none()
        if hasattr(field, "quick_add"):
            field.quick_add = False
        if hasattr(field.widget, "quick_add_context"):
            field.widget.quick_add_context = None
        if name in ("group", "site"):
            continue
        if not validate:
            key = form.add_prefix(name)
            if field.disabled:
                continue
            if key in submitted or (
                not opened
                and not field.widget.value_omitted_from_data(submitted, {}, key)
            ):
                value = field.widget.value_from_datadict(submitted, {}, key)
            elif opened and name in initial:
                value = initial[name]
            else:
                continue
            if hasattr(field, "queryset"):
                try:
                    value = field.prepare_value(field.clean(value))
                except (forms.ValidationError, ValueError, TypeError):
                    value = None
            form.initial[name] = value
    if opened:
        status = submitted.get("status")
        form.initial["status"] = status if form.fields["status"].valid_value(status) else ""
    return form


def build_group_form(user, submitted, scope_type_id, permitted_scope, validate):
    """Native group form; scope is inherited, never accepted from child inputs."""
    data = submitted.copy()
    opened = "new_group-name" not in submitted
    combined_scope = uses_combined_scope(VLANGroupForm.base_fields)
    type_input, object_input = scope_input_names(VLANGroupForm.base_fields)

    for name in ("scope_type", "scope", "scope_content_type", "scope_object_id"):
        data.pop("new_group-" + name, None)

    scope_id = permitted_scope.pk if permitted_scope is not None else None

    if scope_type_id and scope_id is not None:
        data["new_group-" + type_input] = str(scope_type_id)
        data["new_group-" + object_input] = str(scope_id)

    instance = VLANGroup(scope=permitted_scope)

    if combined_scope:
        initial = {
            "scope": [scope_type_id, scope_id],
            type_input: scope_type_id,
            object_input: scope_id,
        }
    else:
        initial = {"scope_type": scope_type_id, "scope": scope_id}

    form = VLANGroupForm(data=data if validate else None, prefix="new_group", initial=initial, instance=instance)
    restrict_form_fields(form, user)
    # Native initialization may clear scope when its type differs from the instance.
    # Restore the already permission-checked inherited object explicitly.
    form.initial.update(initial)
    if permitted_scope is not None:
        form.fields["scope"].queryset = type(permitted_scope).objects.restrict(user, "view").filter(pk=scope_id)
    form.fields["scope"].disabled = True
    for name, field in form.fields.items():
        if name in ("scope_type", "scope"):
            field.disabled = True
            continue
        if hasattr(field, "queryset") and not hasattr(field.queryset, "restrict"):
            field.queryset = field.queryset.none()
        if hasattr(field, "quick_add"):
            field.quick_add = False
        if hasattr(field.widget, "quick_add_context"):
            field.widget.quick_add_context = None
        if not validate and not field.disabled:
            key = form.add_prefix(name)
            if key not in data and (
                opened
                or field.widget.value_omitted_from_data(data, {}, key)
            ):
                continue
            value = field.widget.value_from_datadict(data, {}, key)
            if hasattr(field, "queryset"):
                try:
                    value = field.prepare_value(field.clean(value))
                except (forms.ValidationError, ValueError, TypeError):
                    value = None
            form.initial[name] = value
    return form

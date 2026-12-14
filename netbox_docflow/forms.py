"""Non-persistent interface for the first documentation increment."""

from django import forms
from ipam.choices import PrefixStatusChoices


class NetworkDocumentationPreviewForm(forms.Form):
    """Visual feedback only; no model binding or persistence."""

    prefix = forms.CharField(
        label="Prefix",
        widget=forms.TextInput(attrs={"placeholder": "192.0.2.0/24"}),
    )
    status = forms.ChoiceField(
        choices=PrefixStatusChoices,
        initial=PrefixStatusChoices.STATUS_ACTIVE,
    )
    description = forms.CharField(required=False, max_length=200)
    is_pool = forms.BooleanField(required=False, label="Is a pool")
    mark_utilized = forms.BooleanField(required=False, label="Mark utilized")


from django import forms


class EmailForm(forms.Form):
    sujet = forms.CharField(
        label="Sujet",
        max_length=200
    )

    verset = forms.CharField(
        label="Verset",
        widget=forms.Textarea(attrs={
            "class": "form-control",
            "rows": 4
        })
    )
    message = forms.CharField(
        label="Message",
        widget=forms.Textarea(attrs={
            "class": "form-control",
            "rows": 6
        })
    )

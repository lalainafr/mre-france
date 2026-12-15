
from django import forms


class EmailForm(forms.Form):
    sujet = forms.CharField(
        label="Sujet",
        max_length=200
    )

    destinataires = forms.CharField(
        label="Destinataires",
        widget=forms.Textarea(attrs={
            "class": "form-control",
            "rows": 2,
            "placeholder": "email1@gmail.com, email2@gmail.com"
        })
    )

    message = forms.CharField(
        label="Message",
        widget=forms.Textarea(attrs={
            "class": "form-control",
            "rows": 6
        })
    )

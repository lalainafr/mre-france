from django import forms

class EmailForm(forms.Form):
    sujet = forms.CharField(
        max_length=200,
        label="Sujet"
    )

    destinataires = forms.CharField(
        label="Adresses e-mail",
        widget=forms.Textarea(attrs={
            'placeholder': 'email1@gmail.com, email2@gmail.com',
            'rows': 3
        })
    )

    message = forms.CharField(
        label="Message",
        widget=forms.Textarea(attrs={
            'rows': 10,
            'placeholder': 'Écrivez votre message ici...'
        })
    )
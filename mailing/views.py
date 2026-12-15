from django.shortcuts import render
from django.contrib import messages
from django.conf import settings
from django.views.decorators.http import require_http_methods
from mailjet_rest import Client

from .forms import EmailForm
import re


@require_http_methods(["GET", "POST"])
def index(request):

    if request.method == "POST":
        form = EmailForm(request.POST)

        if form.is_valid():

            sujet = form.cleaned_data["sujet"]
            message = form.cleaned_data["message"]

            destinataires = [
                email.strip()
                for email in form.cleaned_data["destinataires"].split(",")
                if email.strip()
            ]

            if not destinataires or any(
                not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", e)
                for e in destinataires
            ):
                messages.error(request, "Adresse e-mail invalide.")
                return render(request, "mailing/index.html", {
                    "form": form
                })

            mailjet = Client(
                auth=(
                    settings.MAILJET_API_KEY,
                    settings.MAILJET_SECRET_KEY
                ),
                version='v3.1'
            )

            data = {
                'Messages': [
                    {
                        "From": {
                            "Email": settings.MAILJET_SENDER_EMAIL,
                            "Name": settings.MAILJET_SENDER_NAME
                        },
                        "To": [
                            {"Email": email}
                            for email in destinataires
                        ],
                        "Subject": sujet,
                        "TextPart": message
                    }
                ]
            }

            try:
                result = mailjet.send.create(data=data)

                if result.status_code == 200:
                    messages.success(
                        request,
                        "Message envoyé avec succès !"
                    )
                    form = EmailForm()
                else:
                    messages.error(
                        request,
                        f"Erreur Mailjet : {result.status_code}"
                    )

            except Exception:
                messages.error(
                    request,
                    "Une erreur est survenue pendant l'envoi."
                )

    else:
        form = EmailForm()

    return render(request, "mailing/index.html", {
        "form": form
    })
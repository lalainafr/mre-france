
from django.shortcuts import render
from django.contrib import messages
from django.conf import settings
from django.views.decorators.http import require_http_methods
from mailjet_rest import Client
import logging
import re

from .forms import EmailForm

logger = logging.getLogger(__name__)


@require_http_methods(["GET", "POST"])
def index(request):

    form = EmailForm(request.POST or None)

    if request.method == "POST":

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

            else:
                try:
                    mailjet = Client(
                        auth=(
                            settings.MAILJET_API_KEY,
                            settings.MAILJET_SECRET_KEY
                        ),
                        version='v3.1'
                    )

                    data = {
                        'Messages': [{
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
                        }]
                    }

                    result = mailjet.send.create(data=data)
                    response_data = result.json()

                    logger.info("Réponse Mailjet : %s", response_data)

                    if result.status_code == 200:
                        messages.success(
                            request,
                            "Votre message a été accepté par Mailjet."
                        )
                        form = EmailForm()
                    else:
                        messages.error(
                            request,
                            f"Erreur Mailjet : {response_data}"
                        )

                except Exception:
                    logger.exception("Erreur Mailjet")
                    messages.error(
                        request,
                        "Erreur pendant l'envoi du message."
                    )

        else:
            messages.error(
                request,
                "Le formulaire contient des erreurs. Vérifiez les champs."
            )

    return render(request, "mailing/index.html", {
        "form": form
    })

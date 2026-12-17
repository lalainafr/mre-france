from django.shortcuts import render
from django.contrib import messages
from django.conf import settings
from django.contrib.auth import get_user_model
from django.views.decorators.http import require_http_methods
from mailjet_rest import Client
from django.db.models import Q
import logging
from .forms import EmailForm
from django.utils import timezone
from .models import Message
from django.shortcuts import render, get_object_or_404, redirect

logger = logging.getLogger(__name__)

User = get_user_model()

# CERATE : Créer un message

@require_http_methods(["GET", "POST"])
def index(request):

    form = EmailForm(request.POST or None)

    if request.method == "POST":

        if form.is_valid():

            sujet = form.cleaned_data["sujet"]
            verset = form.cleaned_data["verset"]
            contenu = form.cleaned_data["message"]

            message_obj = Message.objects.create(
            sujet=sujet,
            verset=verset,
            contenu=contenu,
            )

            # Récupérer les utilisateurs ayant une adresse e-mail
            # et ayant accepté de recevoir les communications.
            destinataires = list(
                User.objects.filter(
                    is_active=True,
                    email__isnull=False
                ).exclude(
                    email=""
                ).values_list(
                    "email", flat=True
                ).distinct()
            )

            if not destinataires:
                messages.warning(
                    request,
                    "Aucun utilisateur avec une adresse e-mail."
                )

            else:
                try:
                    mailjet = Client(
                        auth=(
                            settings.MAILJET_API_KEY,
                            settings.MAILJET_SECRET_KEY
                        ),
                        version='v3.1'
                    )

                    # Envoyer par groupes de 50 destinataires
                    for i in range(0, len(destinataires), 50):

                        groupe = destinataires[i:i + 50]

                        data = {
                            'Messages': [{
                                "From": {
                                    "Email": settings.MAILJET_SENDER_EMAIL,
                                    "Name": settings.MAILJET_SENDER_NAME
                                },
                            "To": [{"Email": settings.MAILJET_SENDER_EMAIL}
                        ],
                            "Bcc": [{"Email": email}
                            for email in groupe
                        ],
                                "Subject": sujet,
                                "TextPart": f"{verset}\n\n{contenu}"
                            }]
                        }

                        result = mailjet.send.create(data=data)

                        if result.status_code != 200:
                            logger.error(
                                "Erreur Mailjet : %s",
                                result.json()
                            )
                            raise Exception(
                                "Échec de l'envoi d'un groupe."
                            )

                        response = result.json()
                        message_status = response.get(
                            "Messages", [{}]
                        )[0].get("Status")

                        if message_status != "success":
                            raise Exception(
                                "Mailjet n'a pas accepté le groupe."
                            )
                            
                            
                    # ==================================
                    # ENREGISTRER LE STATUT DU MESSAGE
                    # ==================================

                    message_obj.envoye = True
                    message_obj.nombre_destinataires = len(destinataires)
                    message_obj.date_envoi = timezone.now()

                    message_obj.save()
                    
                    # ==================================
                    # CONFIRMATION DE L'ENVOI
                    # ==================================

                    messages.success(
                        request,
                        f"Message accepté par Mailjet pour "
                        f"{len(destinataires)} utilisateurs."
                    )

                    form = EmailForm()

                except Exception:
                    logger.exception("Erreur envoi mailing")
                    messages.error(
                        request,
                        "Une erreur est survenue pendant l'envoi. "
                        "Consultez les logs."
                    )

    return render(request, "mailing/index.html", {
        "form": form,
    })
    

# # DETAIL : Détail du message

# def message_detail(request, pk):
#     message = get_object_or_404(Message, pk=pk)
#     return render(request, 'mailing/message_detail.html', {
#         'message': message
# })


# READ : Liste des messages
def liste_messages(request):
    messages_list = Message.objects.all()

    return render(request, 'messages/liste.html', {
        'messages_list': messages_list
    })


# READ : Détail d'un message
def detail_message(request, pk):
    message = get_object_or_404(Message, pk=pk)

    return render(request, 'messages/detail.html', {
        'message': message
    })


# EDIT : Modifier un message
def modifier_message(request, pk):
    message = get_object_or_404(Message, pk=pk)

    if request.method == 'POST':
        sujet = request.POST.get('sujet', '').strip()
        verset = request.POST.get('verset', '').strip()
        contenu = request.POST.get('contenu', '').strip()

        if not sujet or not contenu:
            messages.error(request, "Le sujet et le contenu sont obligatoires.")
        else:
            message.sujet = sujet
            message.verset = verset
            message.contenu = contenu
            message.save()

            messages.success(request, "Message modifié avec succès.")
            return redirect('liste_messages')

    return render(request, 'messages/modifier.html', {
        'message': message
    })


# DELETE : Supprimer un message
def supprimer_message(request, pk):
    message = get_object_or_404(Message, pk=pk)

    if request.method == 'POST':
        message.delete()
        messages.success(request, "Message supprimé avec succès.")
        return redirect('liste_messages')

    return render(request, 'messages/supprimer.html', {
        'message': message
    })

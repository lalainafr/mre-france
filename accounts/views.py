from django.contrib import messages
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from django.shortcuts import redirect, render
from django.urls import reverse
from django.utils.http import urlsafe_base64_encode, urlsafe_base64_decode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth.tokens import default_token_generator
from django.views.decorators.http import require_POST

from .forms import RegisterForm, ProfileForm


User = get_user_model()


def register_view(request):
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")

    form = RegisterForm(request.POST or None)

    if request.method == "POST" and form.is_valid():

        user = form.save(commit=False)
        user.is_active = False
        user.save()

        # Génération du lien unique d'activation
        uid = urlsafe_base64_encode(force_bytes(user.pk))
        token = default_token_generator.make_token(user)

        activation_path = reverse(
            "accounts:activate",
            kwargs={"uidb64": uid, "token": token}
        )

        activation_url = request.build_absolute_uri(activation_path)

        # Envoi du mail via Mailjet
        subject = "Activez votre compte MRE France"

        message = f"""
Bonjour {user.get_full_name() or user.username},

Bienvenue sur l'Eglise MRE France !

Votre inscription a bien été prise en compte.

Pour activer votre compte, cliquez sur le lien suivant :

{activation_url}

Si vous n'êtes pas à l'origine de cette inscription,
ignorez cet e-mail.

Que Dieu vous bénisse !

L'équipe MRE France
"""

        try:
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [user.email],
                fail_silently=False,
            )

            messages.success(
                request,
                "Votre inscription est enregistrée. "
                "Un e-mail d'activation vient de vous être envoyé."
            )

        except Exception:
            # Le compte reste inactif si l'envoi échoue.
            messages.error(
                request,
                "Votre compte a été créé, mais l'envoi de l'e-mail "
                "a échoué. Veuillez contacter l'administration."
            )

        return redirect("accounts:login")

    return render(request, "accounts/register.html", {"form": form})


def activate_account_view(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        user = User.objects.get(pk=uid)

    except (TypeError, ValueError, OverflowError, User.DoesNotExist):
        user = None

    if user is not None and not user.is_active:
        if default_token_generator.check_token(user, token):
            user.is_active = True
            user.save(update_fields=["is_active"])

            messages.success(
                request,
                "Votre compte a été activé avec succès. "
                "Vous pouvez maintenant vous connecter."
            )
            return redirect("accounts:login")

    elif user is not None and user.is_active:
        messages.info(request, "Votre compte est déjà activé.")
        return redirect("accounts:login")

    messages.error(
        request,
        "Le lien d'activation est invalide ou a expiré."
    )

    return redirect("accounts:login")

def login_view(request):
    if request.user.is_authenticated:
        messages.success(request, "Vous êtes connecté")
        return redirect("accounts:dashboard")
    error = None
    if request.method == "POST":
        identifier = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        from django.contrib.auth import get_user_model
        User = get_user_model()
        user_obj = User.objects.filter(email__iexact=identifier).first() if "@" in identifier else None
        username = user_obj.username if user_obj else identifier
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect(request.GET.get("next") or "accounts:dashboard")
        error = "Identifiants incorrects. Vérifiez votre saisie."
    return render(request, "accounts/login.html", {"error": error})

@login_required
def dashboard_view(request):
    return render(request, "accounts/dashboard.html")

@login_required
def profile_view(request):
    form = ProfileForm(request.POST or None, instance=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Votre profil a été mis à jour.")
        return redirect("accounts:profile")
    return render(request, "accounts/profile.html", {"form": form})

@login_required
def password_change_view(request):
    from django.contrib.auth.forms import PasswordChangeForm
    from django.contrib.auth import update_session_auth_hash
    form = PasswordChangeForm(user=request.user, data=request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        update_session_auth_hash(request, user)
        messages.success(request, "Votre mot de passe a été modifié.")
        return redirect("accounts:dashboard")
    return render(request, "accounts/password_change.html", {"form": form})

@require_POST
def logout_view(request):
    logout(request)
    messages.info(request, "Vous êtes déconnecté.")
    return redirect("accounts:login")

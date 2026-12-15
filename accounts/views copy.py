from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST
from .forms import RegisterForm, ProfileForm

def register_view(request):
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        # Authentification avec le backend standard après création du compte.
        login(request, user, backend="django.contrib.auth.backends.ModelBackend")
        messages.success(request, "Votre compte a été créé avec succès.")
        return redirect("accounts:dashboard")
    return render(request, "accounts/register.html", {"form": form})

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

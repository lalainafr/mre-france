from django.contrib import messages
from django.core.mail import send_mail
from django.shortcuts import render, redirect
from django.conf import settings
from .models import Event, Sermon

def home(request):
    return render(request, "church/home.html", {
        "events": Event.objects.filter(published=True)[:3],
        "sermons": Sermon.objects.filter(published=True)[:3],
    })

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        email = request.POST.get("email", "").strip()
        message = request.POST.get("message", "").strip()
        if name and email and message:
            # Configure EMAIL_* settings before enabling real delivery.
            messages.success(request, "Merci pour votre message. Nous vous répondrons bientôt.")
            return redirect("contact")
        messages.error(request, "Merci de remplir tous les champs.")
    return render(request, "church/contact.html")

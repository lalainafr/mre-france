from django.contrib import admin
from .models import Message


@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):

    list_display = (
        'sujet',
        'nombre_destinataires',
        'envoye',
        'date_creation',
        'date_envoi',
    )

    list_filter = ('envoye', 'date_creation')

    search_fields = ('sujet', 'contenu')

    readonly_fields = ('date_creation', 'date_envoi')
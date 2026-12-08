from django.contrib import admin
from .models import Event, Sermon

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ("title", "date", "location", "published")
    list_filter = ("published", "date")
    search_fields = ("title", "description")

@admin.register(Sermon)
class SermonAdmin(admin.ModelAdmin):
    list_display = ("title", "speaker", "preached_on", "published")
    list_filter = ("published", "preached_on")
    search_fields = ("title", "speaker")

from django.contrib import admin
from django.urls import path, include
from church import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("contact/", views.contact, name="contact"),
    path('message-mailing/', include('mailing.urls')),
    path('accounts/', include('accounts.urls')),
]

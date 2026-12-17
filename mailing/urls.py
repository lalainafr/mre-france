from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    # path('message/<int:pk>/', views.message_detail, name='message_detail'),
    path('messages/', views.liste_messages, name='liste_messages'),

    path('messages/<int:pk>/', views.detail_message, name='detail_message'),

    path('messages/modifier/<int:pk>/', views.modifier_message, name='modifier_message'),

    path('messages/supprimer/<int:pk>/', views.supprimer_message, name='supprimer_message'),
]


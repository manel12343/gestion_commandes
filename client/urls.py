from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.liste_client, name='liste_client'),
    path('modifier_client/<int:pk>/', views.modifier_client, name='modifier_client'),
    path('supprimer_client/<int:pk>/', views.supprimer_client, name='supprimer_client'),
    path('ajouter_client/', views.ajouter_client, name='ajouter_client'),
    path('<str:pk>/', views.list_client, name='client'),


]

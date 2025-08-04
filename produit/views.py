from django.shortcuts import render
from commande.models import Commande
from client.models import Client
from django.contrib.auth.decorators import login_required
from .models import Produit
from django.http import HttpResponse
# Create your views here.
@login_required(login_url='acces')
def home(request):
    commandes=Commande.objects.all()
    clients=Client.objects.all()
    context={'commandes':commandes,'clients':clients}
    return render(request,'produit/acceuil.html',context)

@login_required(login_url='acces')
def produits(request):
    produits = Produit.objects.all()
    return render(request, 'produit/produits.html', {'produits': produits})
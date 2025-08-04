from django.shortcuts import render, redirect, get_object_or_404
from .models import Client
from commande.models import Commande
from commande.filters import CommandeFilter
from django.contrib.auth.decorators import login_required
from .forms import ClientForm
from django.shortcuts import render, get_object_or_404

# ✅ Détail client
@login_required(login_url='acces')
def list_client(request, pk):
    client = get_object_or_404(Client, id=pk)
    commande = client.commande_set.all()
    commande_totale = commande.count()
    myFilter = CommandeFilter(request.GET, queryset=commande)
    commande = myFilter.qs

    context = {
        'client': client,
        'commande': commande,
        'commande_totale': commande_totale,
        'myFilter': myFilter
    }
    return render(request, 'client/list_client.html', context)

# ✅ Ajouter un nouveau client
@login_required(login_url='acces')
def ajouter_client(request):
    form = ClientForm()
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('acceuil')  # redirige vers la page d’accueil

    return render(request, 'client/ajouter_client.html', {'form': form})
@login_required(login_url='acces')
def modifier_client(request, pk):
    client = get_object_or_404(Client, pk=pk)

    if request.method == 'POST':
        form = ClientForm(request.POST, instance=client)
        if form.is_valid():
            form.save()
            # rediriger après sauvegarde
            return redirect('client', pk=client.pk)
    else:
        form = ClientForm(instance=client)

    # Assure-toi de passer client dans le contexte
    return render(request, 'client/modifier_client.html', {'form': form, 'client': client})

@login_required(login_url='acces')
def supprimer_client(request, pk):
    client = get_object_or_404(Client, id=pk)
    if request.method == 'POST':
        client.delete()
        return redirect('acceuil')
    return render(request, 'client/supprimer_client.html', {'client': client})

@login_required(login_url='acces')
def liste_client(request):
    clients = Client.objects.all()
    print(clients)
    return render(request, 'client/liste_client.html', {'clients': clients})
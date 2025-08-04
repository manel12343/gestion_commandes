from django.contrib.auth import authenticate,login,logout
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from .forms import CreerUtilisateur
from django.contrib import messages  # <-- جديد



def inscriptionPage(request):
    form = CreerUtilisateur()
    if request.method == 'POST':
        form = CreerUtilisateur(request.POST)
        if form.is_valid():
            form.save()
            user=form.cleaned_data.get('username')
            messages.success(request, "Compte créé avec succès pour  "+user)
            return redirect('acces')  # <-- توجه المستخدم بعد التسجيل
        else :
            messages.error(request,"Erreur dans le formulaire. Veuillez vérifier les champs.")

    context = {'form': form}
    return render(request, 'compte/inscription.html', context)


def accesPage(request):
    context={}
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('acceuil')
        else:
            messages.info(request,"l'Utilisateur ou le Mot de pass non valide")
    return render(request,'compte/acces.html',context)


def logoutUser(request):
    logout(request)
    return redirect('acces')
from django.shortcuts import render


def accueil(request):
    return render(request, 'events/accueil.html')
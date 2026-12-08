from django.shortcuts import render
from events.models import Events

MEMBRES = [
    {"nom": "Deodat AMEVOR", "role": "..."},
    {"nom": "Naïma ALI KOSSO", "role": "..."},
    {"nom": "Max PILATO", "role": "..."},
]

def index(request):
    return render(request, 'events/index.html')

def about(request):
    return render(request, "events/about.html", {"membres": MEMBRES})

def liste_evenements(request):
    evenements = (
        Events.objects
        .select_related("categoryId", "user_id")   # évite une requête SQL par événement
        .order_by("dateOn")
    )
    return render(request, "events/evenements.html", {"evenements": evenements})
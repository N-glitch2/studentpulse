from django.shortcuts import render

MEMBRES = [
    {"nom": "Deodat AMEVOR", "role": "..."},
    {"nom": "Naïma ALI KOSSO", "role": "..."},
    {"nom": "Max PILATO", "role": "..."},
]

def index(request):
    return render(request, 'events/index.html')

def about(request):
    return render(request, "events/about.html", {"membres": MEMBRES})
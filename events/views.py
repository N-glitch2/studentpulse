from django.shortcuts import render
from events.models import Events, Category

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
    category_id = request.GET.get("category")
    categories = Category.objects.all()

    events = (
        Events.objects
        .select_related("categoryId", "user_id")
        .order_by("dateOn")
    )

    if category_id:
        category = Category.objects.filter(id=category_id).first()

        if category:
            events = category.evenement.all().order_by("dateOn")
        else:
            events = Events.objects.none()

    return render(request, "events/evenements.html",
        {
            "evenements": events,
            "categories": categories,
            "category_id": category_id,
        }
    )

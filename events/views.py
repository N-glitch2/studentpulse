from django.shortcuts import render
from events.models import Events, Category
from django.utils import timezone

MEMBRES = [
    {"nom": "Deodat AMEVOR", "role": "..."},
    {"nom": "Naïma ALI KOSSO", "role": "..."},
    {"nom": "Max PILATO", "role": "..."},
]

def index(request):
    now = timezone.now()
    upcoming_events_count = Events.objects.filter(dateOn__gte=now).count()

    return render(
        request,
        'events/index.html',
        {"upcoming_events_count": upcoming_events_count}
    )

def about(request):
    return render(request, "events/about.html", {"membres": MEMBRES})



def liste_evenements(request):
    category_id = request.GET.get("category")
    categories = Category.objects.all()
    now = timezone.now()

    events = (
        Events.objects
        .filter(dateOn__gte=now)
        .select_related("categoryId", "user_id")
        .order_by("dateOn")
        
    )
    selected_category = None

    if category_id:
        category = Category.objects.filter(id=category_id).first()

        if category:            
            selected_category = category
            events = (
                category.evenement
                .filter(dateOn__gte=now)
                .select_related("categoryId", "user_id")
                .order_by("dateOn")
            )
        else:
            events = Events.objects.none()
    return render(request, "events/evenements.html",
        {
            "evenements": events,
            "categories": categories,
            "category_id": category_id,
            "selected_category": selected_category,
        }
    )

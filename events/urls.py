from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path("evenements/", views.liste_evenements, name="evenements"),
    path("a-propos/", views.about, name="a_propos"),
]

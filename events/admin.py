from django.contrib import admin 
# « .models » = le fichier models.py du même dossier 
from .models import *
# Rend le modèle Auteur gérable depuis /admin/ 
admin.site.register(Category)


# @admin.register relie LivreAdmin au modèle Livre 
@admin.register(Events) 
class EventAdmin(admin.ModelAdmin): 
    
    list_display = ["name", "dateOn", "categoryId"] 
    # Les filtres affichés sur le côté droit 
    list_filter = ["categoryId"] 
    # Où cherche la barre de recherche ; 

    search_fields = ["name"] 
from django.contrib import admin 
# « .models » = le fichier models.py du même dossier 
from .models import *
# Rend le modèle Auteur gérable depuis /admin/ 
admin.site.register(Category)


# @admin.register relie LivreAdmin au modèle Livre 
@admin.register(Events)
class EventsAdmin(admin.ModelAdmin):
    list_display = ("name", "categoryId", "dateOn", "lieu", "user_id")
    list_filter = ("categoryId",)
    search_fields = ("name", "lieu")
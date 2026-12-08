from django.db import models
from django.conf import settings
from django.db.models import CASCADE, PROTECT

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, blank=False)

    def __str__(self): 
            return self.name
    
# Un modèle = une table 
class Events(models.Model): 
    # le nom de l'évènement
    name = models.CharField(max_length=100, blank=False)

    # la description de chaque évènement
    description = models.TextField(blank=True)

    # date de l'évènement
    dateOn = models.DateTimeField(blank=False)

    # lieu de l'évènement
    lieu = models.CharField(max_length=100, blank=False)

    # la categorie de l'évènment
    categoryId = models.ForeignKey(
        Category, on_delete=PROTECT, related_name="evenement"
    )

    #
    user_id = models.ForeignKey(
        settings.AUTH_USER_MODEL, blank=False, on_delete=CASCADE, related_name="evenement"
    )

    def __str__(self): 
        return f"{self.name}, {self.dateOn}, {self.categoryId}"


from django.db import models

class Saisie(models.Model):
    nom = models.CharField(max_length=100)
    quantite = models.IntegerField()
    cree_le = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nom} ({self.quantite})"
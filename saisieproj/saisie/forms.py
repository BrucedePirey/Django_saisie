from django import forms
from .models import Saisie

class SaisieForm(forms.ModelForm):
    class Meta:
        model = Saisie
        fields = ["nom", "quantite"]
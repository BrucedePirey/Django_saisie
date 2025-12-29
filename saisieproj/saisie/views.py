from django.shortcuts import render, redirect
from .forms import SaisieForm

def saisie_view(request):
    if request.method == "POST":
        form = SaisieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("saisie")
    else:
        form = SaisieForm()
    return render(request, "saisie/form.html", {"form": form})
from django.shortcuts import render
from .models import Article

def home(request):
    articles = Article.objects.all()  # Barcha maqolalarni olib keladi
    return render(request, "home.html", {"articles": articles})

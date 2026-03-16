from django.shortcuts import render
from googletrans import Translator

# Create your views here.
def home(request):
    context = {}
    return render(request, 'translatorApp/home.html', context)
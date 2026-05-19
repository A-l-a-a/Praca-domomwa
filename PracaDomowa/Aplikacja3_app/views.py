from django.shortcuts import render
from .models import Nazwa
# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def wonsz_glowny(request):
    return HttpResponse("<h1>Strona o wenszach</h1>")

def o_wenszu(request, value):
    return HttpResponse("Spotkales " + str(value) + " wensze")

def nazwa_wensza(request, id):
    nazwa = Nazwa.objects.get(id=id)
    return HttpResponse("<h1>Nazwa " + str(nazwa) + "</h1>")
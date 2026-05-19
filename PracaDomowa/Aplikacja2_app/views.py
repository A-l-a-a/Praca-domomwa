from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def koliber_glowny(request):
    return HttpResponse("<h1>Strona o kolibrach</h1>")

def o_kolibrze(request):
    return HttpResponse("Kolibry nie są ok")
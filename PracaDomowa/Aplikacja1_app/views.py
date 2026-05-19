from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def bober_glowny(request):
    return HttpResponse("<h1>Strona o bobrach</h1>")

def o_bobrze(request):
    return HttpResponse("Bobry sa ok<")
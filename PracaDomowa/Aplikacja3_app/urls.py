from django.contrib import admin
from django.urls import path, include
from .views import wonsz_glowny
from .views import o_wenszu
from .views import nazwa_wensza

urlpatterns = [
    path('', wonsz_glowny, name='wonsz glowny'),
    path('o_wenszu/<int:value>/', o_wenszu, name='o wenszu'),
    path('nazwa_wensza/<int:id>', nazwa_wensza, name='nazwa wensza'),
]
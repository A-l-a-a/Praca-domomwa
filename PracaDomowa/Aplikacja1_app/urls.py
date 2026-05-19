from django.contrib import admin
from django.urls import path, include
from .views import bober_glowny
from .views import o_bobrze

urlpatterns = [
    path('', bober_glowny, name='bober glowny'),
    path('o_bobrze/', o_bobrze, name='o_bobrze'),
]
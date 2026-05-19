from django.contrib import admin
from django.urls import path, include
from .views import koliber_glowny
from .views import o_kolibrze

urlpatterns = [
    path('', koliber_glowny, name='koliber glowny'),
    path('o_kolibrze/', o_kolibrze, name='o kolibrze'),
]
from os import name
from django.urls import path
from django.contrib import admin
from AccountApp.views import homePage,doctorList

urlpatterns = [path('home/<str:name>',homePage,name='home'),
               path('doctors/', doctorList, name='doctor_list'),
               ]
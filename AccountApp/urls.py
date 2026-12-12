from os import name
from django.urls import path
from django.contrib import admin
from AccountApp.views import homePage, doctorList, addDoctorView, updateDoctorView, detailDoctorView

urlpatterns = [path('home/<str:name>',homePage,name='home'),
               path('doctors/', doctorList, name='doctor_list'),
               path('addDoctor/', addDoctorView.as_view(), name='addDoctor'),
               path('updateDoctor/<int:pk>/', updateDoctorView.as_view(), name='updateDoctor'),
               path('detailDoctor/<int:pk>/', detailDoctorView.as_view(), name='detailDoctor'),
               ]
from django.shortcuts import render
from django.http import HttpResponse

from .models import Doctor


def homePage(request, name):
    return HttpResponse(f"Hello !, {name}")


def doctorList(request):
    doctors = Doctor.objects.prefetch_related('specialties').order_by('last_name', 'first_name')
    return render(request, 'Account/doctor_list.html', {'doctors': doctors})
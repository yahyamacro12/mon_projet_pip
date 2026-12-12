from django.shortcuts import render
from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView ,DetailView

from .forms import DoctorForm, DoctorUpdateForm

from .models import Doctor


def homePage(request, name):
    return HttpResponse(f"Hello !, {name}")


def doctorList(request):
    doctors = Doctor.objects.prefetch_related('specialties').order_by('last_name', 'first_name')
    return render(request, 'Account/doctor_list.html', {'doctors': doctors})

class addDoctorView(CreateView):
    model = Doctor
    form_class = DoctorForm
    template_name = 'Account/form.html'
    success_url = reverse_lazy('doctor_list')


class updateDoctorView(UpdateView):
    model = Doctor
    form_class = DoctorUpdateForm
    template_name = 'Account/form.html'
    success_url = reverse_lazy('doctor_list')

class detailDoctorView(DetailView):
    model = Doctor
    template_name = 'Account/detailDoctor.html'
    context_object_name = 'doctor'  # dans le template : {{ doctor }} au lieu de {{ object }}
    pk_url_kwarg = 'pk'  # nom du paramètre dans l'URL (pk par défaut)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # self.object = le médecin récupéré grâce au pk de l'URL
        # appointments = related_name défini dans le modèle Appointment
        context['liste_app'] = self.object.appointments.select_related('patient')
        return context
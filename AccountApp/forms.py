from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import Doctor


class DoctorForm(UserCreationForm):
    """Ajout : mot de passe + confirmation, haché automatiquement."""
    class Meta(UserCreationForm.Meta):
        model = Doctor
        fields = ('username', 'first_name', 'last_name', 'email',
                  'phone', 'license_number', 'specialties')
        widgets = {'specialties': forms.CheckboxSelectMultiple}


class DoctorUpdateForm(forms.ModelForm):
    """Modification : pas de mot de passe, n° d'ordre figé."""
    class Meta:
        model = Doctor
        fields = ('username', 'first_name', 'last_name', 'email',
                  'phone', 'license_number', 'specialties')
        widgets = {'specialties': forms.CheckboxSelectMultiple}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['license_number'].disabled = True  # identifiant métier non modifiable
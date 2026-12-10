from django import forms
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.password_validation import validate_password
from django.db.models import Count
from AppointmentApp.admin import AppointmentInline
from .models import User, Doctor, Patient, Specialty



# ---------- User ----------
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles", {
            'classes': ('wide',),
            'fields': ('first_name', 'last_name', 'email'),
        }),
    )


# ---------- Specialty ----------
@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('name', 'nb_doctors')
    search_fields = ('name',)

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(_nb_doctors=Count('doctors'))

    @admin.display(description="Nombre de médecins", ordering='_nb_doctors')
    def nb_doctors(self, obj):
        return obj._nb_doctors


# ---------- Formulaire commun : mot de passe haché ----------
class AccountForm(forms.ModelForm):
    new_password = forms.CharField(
        label="Mot de passe",
        widget=forms.PasswordInput,
        required=False,
        help_text="Laisser vide pour conserver le mot de passe actuel.",
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.instance.pk:  # formulaire « Ajouter »
            self.fields['new_password'].required = True
            self.fields['new_password'].help_text = ""

    def clean_new_password(self):
        pwd = self.cleaned_data.get('new_password')
        if pwd:
            validate_password(pwd, self.instance)
        return pwd

    def save(self, commit=True):
        user = super().save(commit=False)
        pwd = self.cleaned_data.get('new_password')
        if pwd:
            user.set_password(pwd)  # toujours haché
        if commit:
            user.save()
            self.save_m2m()
        return user


# ---------- Doctor ----------
@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    form = AccountForm

    list_display = ('username', 'last_name', 'first_name', 'license_number', 'phone', 'email')
    list_filter = ('specialties',)
    search_fields = ('username', 'last_name', 'first_name', 'license_number', 'email')
    ordering = ('last_name', 'first_name')
    filter_horizontal = ('specialties',)

    fieldsets = (
        ("Compte", {'fields': ('username', 'new_password', 'first_name', 'last_name', 'email')}),
        ("Médecin", {'fields': ('phone', 'license_number', 'specialties')}),
    )

    def get_readonly_fields(self, request, obj=None):
        if obj:  # modification : identifiant métier figé
            return ('license_number',)
        return ()


# ---------- Patient ----------
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    form = AccountForm
    inlines = [AppointmentInline]
    list_display = ('username', 'last_name', 'first_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('username', 'last_name', 'first_name', 'national_id', 'phone')
    ordering = ('last_name', 'first_name')

    fieldsets = (
        ("Compte", {'fields': ('username', 'new_password', 'first_name', 'last_name', 'email')}),
        ("Patient", {'fields': ('phone', 'birth_date', 'national_id')}),
    )

    def get_readonly_fields(self, request, obj=None):
        if obj:  # modification : CIN figé
            return ('national_id',)
        return ()
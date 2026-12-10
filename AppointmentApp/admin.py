from django.contrib import admin

from .models import Appointment


# ---------- Inline : historique des RDV dans la fiche patient ----------
class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0                         # pas de formulaires vides par défaut
    ordering = ('-appointment_date',) # du plus récent au plus ancien
    show_change_link = True           # lien vers la fiche complète du RDV
    autocomplete_fields = ('doctor',)
    readonly_fields = ('created_at', 'updated_at')
    fields = ('doctor', 'appointment_date', 'duration_minutes', 'status',
              'reason', 'prescription', 'created_at', 'updated_at')


# ---------- Admin des rendez-vous ----------
@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('appointment_date', 'doctor', 'patient', 'status', 'duration_minutes')
    list_filter = ('status', 'doctor', 'appointment_date')
    list_editable = ('status',)
    list_select_related = ('doctor', 'patient')
    search_fields = ('reason',
                     'patient__last_name', 'patient__first_name', 'patient__national_id',
                     'doctor__last_name', 'doctor__license_number')
    date_hierarchy = 'appointment_date'
    autocomplete_fields = ('doctor', 'patient')
    readonly_fields = ('created_at', 'updated_at')
    actions = ['confirm_appointments', 'cancel_appointments']

    fieldsets = (
        ("Rendez-vous", {'fields': ('doctor', 'patient', 'appointment_date',
                                    'duration_minutes', 'status')}),
        ("Consultation", {'fields': ('reason', 'prescription')}),
        ("Historique", {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )

    @admin.action(description="Confirmer les rendez-vous sélectionnés")
    def confirm_appointments(self, request, queryset):
        n = queryset.update(status=Appointment.Status.CONFIRMED)
        self.message_user(request, f"{n} rendez-vous confirmé(s).")

    @admin.action(description="Annuler les rendez-vous sélectionnés")
    def cancel_appointments(self, request, queryset):
        n = queryset.update(status=Appointment.Status.CANCELLED)
        self.message_user(request, f"{n} rendez-vous annulé(s).")
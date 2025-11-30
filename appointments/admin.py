from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'patient', 'date', 'time', 'location', 'created_at')
    list_filter = ('date', 'created_at')
    search_fields = ('doctor', 'patient__name', 'patient__email', 'location')
    readonly_fields = ('created_at', 'updated_at')




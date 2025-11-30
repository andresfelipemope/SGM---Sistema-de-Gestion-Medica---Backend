from django.contrib import admin
from .models import PatientProfile, CaregiverPatientRelation


@admin.register(PatientProfile)
class PatientProfileAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'user', 'date_of_birth', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email', 'user__email')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(CaregiverPatientRelation)
class CaregiverPatientRelationAdmin(admin.ModelAdmin):
    list_display = ('caregiver', 'patient', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at')
    search_fields = ('caregiver__email', 'patient__name', 'patient__email')
    readonly_fields = ('created_at',)




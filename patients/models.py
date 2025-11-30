from django.db import models
from django.core.exceptions import ValidationError
from accounts.models import User


class PatientProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='patientprofile'
    )
    name = models.CharField(max_length=200)
    email = models.EmailField()
    date_of_birth = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'patient_profiles'
        verbose_name = 'Perfil de Paciente'
        verbose_name_plural = 'Perfiles de Pacientes'
    
    def __str__(self):
        return f"{self.name} ({self.email})"
    
    def clean(self):
        # Validar que el email coincida con el email del usuario
        if self.user and self.email != self.user.email:
            raise ValidationError({
                'email': 'El email debe coincidir con el email del usuario'
            })
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)


class CaregiverPatientRelation(models.Model):
    caregiver = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='cared_patients',
        limit_choices_to={'user_type': 'cuidador'}
    )
    patient = models.ForeignKey(
        PatientProfile,
        on_delete=models.CASCADE,
        related_name='caregivers'
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'caregiver_patient_relations'
        verbose_name = 'Relación Cuidador-Paciente'
        verbose_name_plural = 'Relaciones Cuidador-Paciente'
        unique_together = ['caregiver', 'patient']
    
    def __str__(self):
        return f"{self.caregiver.email} -> {self.patient.name}"
    
    def clean(self):
        # Validar que el caregiver sea realmente un cuidador
        if self.caregiver and self.caregiver.user_type != 'cuidador':
            raise ValidationError({
                'caregiver': 'El usuario debe ser de tipo cuidador'
            })
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)




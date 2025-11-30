from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from patients.models import PatientProfile


class Appointment(models.Model):
    patient = models.ForeignKey(
        PatientProfile,
        on_delete=models.CASCADE,
        related_name='appointments'
    )
    doctor = models.CharField(max_length=200)
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=200, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'appointments'
        verbose_name = 'Cita Médica'
        verbose_name_plural = 'Citas Médicas'
        ordering = ['date', 'time']
    
    def __str__(self):
        return f"{self.doctor} - {self.patient.name} - {self.date} {self.time}"
    
    def clean(self):
        errors = {}
        now = timezone.now()
        today = now.date()
        current_time = now.time()
        
        # Validar que date no sea anterior a hoy
        if self.date and self.date < today:
            errors['date'] = 'La fecha no puede ser anterior a la fecha actual'
        
        # Si date es hoy, validar que time no sea anterior a la hora actual
        if self.date and self.date == today:
            if self.time and self.time < current_time:
                errors['time'] = 'Si la cita es hoy, la hora no puede ser anterior a la hora actual'
        
        if errors:
            raise ValidationError(errors)
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)




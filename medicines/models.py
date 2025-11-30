from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from patients.models import PatientProfile


class Medicine(models.Model):
    patient = models.ForeignKey(
        PatientProfile,
        on_delete=models.CASCADE,
        related_name='medicines'
    )
    name = models.CharField(max_length=200)
    dose = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    times = models.JSONField(default=list)  # Array de strings con horarios
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'medicines'
        verbose_name = 'Medicina'
        verbose_name_plural = 'Medicinas'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.name} - {self.patient.name}"
    
    def clean(self):
        errors = {}
        
        # Validar que start_date no sea anterior a hoy
        if self.start_date and self.start_date < timezone.now().date():
            errors['start_date'] = 'La fecha de inicio no puede ser anterior a la fecha actual'
        
        # Validar que end_date no sea anterior a start_date
        if self.end_date and self.start_date:
            if self.end_date < self.start_date:
                errors['end_date'] = 'La fecha de fin no puede ser anterior a la fecha de inicio'
        
        # Validar que times sea un array no vacío
        if not isinstance(self.times, list) or len(self.times) == 0:
            errors['times'] = 'Debe proporcionar al menos un horario'
        else:
            # Validar formato de horarios (HH:MM)
            import re
            time_pattern = re.compile(r'^([0-1][0-9]|2[0-3]):[0-5][0-9]$')
            for time_str in self.times:
                if not isinstance(time_str, str) or not time_pattern.match(time_str):
                    errors['times'] = f'El horario "{time_str}" no tiene el formato correcto (HH:MM)'
                    break
        
        if errors:
            raise ValidationError(errors)
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)




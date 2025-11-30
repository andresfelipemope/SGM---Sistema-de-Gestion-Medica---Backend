from rest_framework import serializers
from django.utils import timezone
from .models import Medicine


class MedicineSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medicine
        fields = (
            'id', 'patient', 'name', 'dose', 'start_date', 
            'end_date', 'times', 'notes', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'created_at', 'updated_at')
    
    def validate_start_date(self, value):
        """Validar que start_date no sea anterior a hoy"""
        if value < timezone.now().date():
            raise serializers.ValidationError(
                "La fecha de inicio no puede ser anterior a la fecha actual"
            )
        return value
    
    def validate_end_date(self, value):
        """Validar que end_date no sea anterior a start_date"""
        start_date = self.initial_data.get('start_date')
        if start_date and value:
            if value < start_date:
                raise serializers.ValidationError(
                    "La fecha de fin no puede ser anterior a la fecha de inicio"
                )
        return value
    
    def validate_times(self, value):
        """Validar que times sea un array no vacío con formato HH:MM"""
        if not isinstance(value, list) or len(value) == 0:
            raise serializers.ValidationError(
                "Debe proporcionar al menos un horario"
            )
        
        import re
        time_pattern = re.compile(r'^([0-1][0-9]|2[0-3]):[0-5][0-9]$')
        
        for time_str in value:
            if not isinstance(time_str, str):
                raise serializers.ValidationError(
                    "Todos los horarios deben ser strings"
                )
            
            if not time_pattern.match(time_str):
                raise serializers.ValidationError(
                    f'El horario "{time_str}" no tiene el formato correcto (HH:MM en formato 24 horas)'
                )
        
        # Eliminar duplicados manteniendo el orden
        seen = set()
        unique_times = []
        for time_str in value:
            if time_str not in seen:
                seen.add(time_str)
                unique_times.append(time_str)
        
        return unique_times
    
    def validate(self, attrs):
        """Validación adicional entre campos"""
        start_date = attrs.get('start_date') or self.instance.start_date if self.instance else None
        end_date = attrs.get('end_date')
        
        if start_date and end_date and end_date < start_date:
            raise serializers.ValidationError({
                'end_date': 'La fecha de fin no puede ser anterior a la fecha de inicio'
            })
        
        return attrs




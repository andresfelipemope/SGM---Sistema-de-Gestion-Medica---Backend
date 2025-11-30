from rest_framework import serializers
from django.utils import timezone
from .models import Appointment


class AppointmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Appointment
        fields = (
            'id', 'patient', 'doctor', 'date', 'time', 
            'location', 'notes', 'created_at', 'updated_at'
        )
        read_only_fields = ('id', 'created_at', 'updated_at')
    
    def validate_date(self, value):
        """Validar que date no sea anterior a hoy"""
        if value < timezone.now().date():
            raise serializers.ValidationError(
                "La fecha no puede ser anterior a la fecha actual"
            )
        return value
    
    def validate(self, attrs):
        """Validar que si date es hoy, time no sea anterior a ahora"""
        date = attrs.get('date')
        time = attrs.get('time')
        now = timezone.now()
        today = now.date()
        current_time = now.time()
        
        if date == today and time:
            if time < current_time:
                raise serializers.ValidationError({
                    'time': 'Si la cita es hoy, la hora no puede ser anterior a la hora actual'
                })
        
        return attrs




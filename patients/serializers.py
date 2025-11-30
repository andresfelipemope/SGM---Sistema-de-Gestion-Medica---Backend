from rest_framework import serializers
from .models import PatientProfile, CaregiverPatientRelation
from accounts.models import User


class PatientProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = PatientProfile
        fields = ('id', 'name', 'email', 'date_of_birth', 'created_at', 'updated_at')
        read_only_fields = ('id', 'created_at', 'updated_at')


class PatientSearchSerializer(serializers.ModelSerializer):
    """
    Serializer simplificado para búsqueda de pacientes
    Solo incluye id, name, email
    """
    class Meta:
        model = PatientProfile
        fields = ('id', 'name', 'email')


class CaregiverPatientRelationSerializer(serializers.ModelSerializer):
    patient = PatientSearchSerializer(read_only=True)
    
    class Meta:
        model = CaregiverPatientRelation
        fields = ('id', 'caregiver', 'patient', 'is_active', 'created_at')
        read_only_fields = ('id', 'created_at')




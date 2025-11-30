from rest_framework import permissions
from patients.models import PatientProfile, CaregiverPatientRelation


class IsPatientOrCaregiver(permissions.BasePermission):
    """
    Permiso que permite acceso si el usuario es el paciente
    o es un cuidador asociado al paciente
    """
    message = "No tienes permiso para acceder a este recurso. Debes ser el paciente o un cuidador asociado."
    
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Si es un paciente, puede acceder a sus propios recursos
        if request.user.is_patient:
            return True
        
        # Si es cuidador, verificamos si está asociado al paciente
        if request.user.is_caregiver:
            return True
        
        return False
    
    def has_object_permission(self, request, view, obj):
        # Para objetos que tienen un atributo 'patient'
        if hasattr(obj, 'patient'):
            patient_profile = obj.patient
            user = request.user
            
            # El paciente puede acceder a sus propios recursos
            if user.is_patient:
                try:
                    return user.patientprofile == patient_profile
                except PatientProfile.DoesNotExist:
                    return False
            
            # Verificar si el cuidador está asociado al paciente
            if user.is_caregiver:
                return CaregiverPatientRelation.objects.filter(
                    caregiver=user,
                    patient=patient_profile,
                    is_active=True
                ).exists()
        
        return False


class IsCaregiver(permissions.BasePermission):
    """
    Permiso que solo permite acceso a cuidadores
    """
    message = "Solo los cuidadores pueden acceder a este recurso."
    
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.is_caregiver


class IsOwnerOrCaregiver(permissions.BasePermission):
    """
    Permiso que permite acceso si el usuario es el dueño del recurso
    o es un cuidador del paciente dueño
    """
    message = "No tienes permiso para realizar esta acción."
    
    def has_object_permission(self, request, view, obj):
        user = request.user
        
        # Para objetos Medicine o Appointment
        if hasattr(obj, 'patient'):
            patient_profile = obj.patient
            
            # El paciente puede gestionar sus propios recursos
            if user.is_patient:
                try:
                    return user.patientprofile == patient_profile
                except PatientProfile.DoesNotExist:
                    return False
            
            # Verificar si el cuidador está asociado al paciente
            if user.is_caregiver:
                return CaregiverPatientRelation.objects.filter(
                    caregiver=user,
                    patient=patient_profile,
                    is_active=True
                ).exists()
        
        return False




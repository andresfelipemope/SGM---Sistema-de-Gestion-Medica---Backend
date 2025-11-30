from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Appointment
from .serializers import AppointmentSerializer
from patients.models import PatientProfile
from accounts.permissions import IsPatientOrCaregiver, IsOwnerOrCaregiver


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated, IsPatientOrCaregiver])
def appointment_list_create(request, patient_id):
    """
    Listar o crear citas médicas de un paciente
    GET /api/patients/{patient_id}/appointments/ - Listar (ordenadas por fecha y hora ascendente)
    POST /api/patients/{patient_id}/appointments/ - Crear
    Solo el paciente o su cuidador pueden acceder
    """
    patient = get_object_or_404(PatientProfile, id=patient_id)
    
    # Verificar permisos
    user = request.user
    has_permission = False
    
    if user.is_patient:
        try:
            has_permission = user.patientprofile == patient
        except PatientProfile.DoesNotExist:
            pass
    
    if not has_permission and user.is_caregiver:
        from patients.models import CaregiverPatientRelation
        has_permission = CaregiverPatientRelation.objects.filter(
            caregiver=user,
            patient=patient,
            is_active=True
        ).exists()
    
    if not has_permission:
        return Response({
            'error': 'No tienes permiso para acceder a las citas de este paciente'
        }, status=status.HTTP_403_FORBIDDEN)
    
    if request.method == 'GET':
        appointments = Appointment.objects.filter(patient=patient).order_by('date', 'time')
        serializer = AppointmentSerializer(appointments, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    elif request.method == 'POST':
        serializer = AppointmentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(patient=patient)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response({
            'error': 'Error de validación',
            'details': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated, IsOwnerOrCaregiver])
def appointment_delete(request, appointment_id):
    """
    Eliminar una cita médica
    DELETE /api/appointments/{appointment_id}/
    Solo el paciente o su cuidador pueden eliminar
    """
    appointment = get_object_or_404(Appointment, id=appointment_id)
    
    # Verificar permisos
    user = request.user
    has_permission = False
    
    if user.is_patient:
        try:
            has_permission = user.patientprofile == appointment.patient
        except PatientProfile.DoesNotExist:
            pass
    
    if not has_permission and user.is_caregiver:
        from patients.models import CaregiverPatientRelation
        has_permission = CaregiverPatientRelation.objects.filter(
            caregiver=user,
            patient=appointment.patient,
            is_active=True
        ).exists()
    
    if not has_permission:
        return Response({
            'error': 'No tienes permiso para eliminar esta cita'
        }, status=status.HTTP_403_FORBIDDEN)
    
    appointment.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)




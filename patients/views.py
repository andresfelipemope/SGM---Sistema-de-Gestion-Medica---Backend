from rest_framework import status, viewsets, filters
from rest_framework.decorators import api_view, permission_classes, action
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.db.models import Q
from .models import PatientProfile, CaregiverPatientRelation
from .serializers import PatientProfileSerializer, PatientSearchSerializer, CaregiverPatientRelationSerializer
from accounts.permissions import IsCaregiver, IsPatientOrCaregiver


@api_view(['GET'])
@permission_classes([IsCaregiver])
def patient_search(request):
    """
    Buscar pacientes por término de búsqueda
    GET /api/patients/search/?q={search_term}
    Solo cuidadores pueden buscar. Retorna pacientes asociados al cuidador.
    """
    search_term = request.query_params.get('q', '').strip()
    
    if not search_term:
        return Response({
            'error': 'Debe proporcionar un término de búsqueda (parámetro q)'
        }, status=status.HTTP_400_BAD_REQUEST)
    
    # Obtener pacientes asociados al cuidador autenticado
    caregiver = request.user
    associated_patients = PatientProfile.objects.filter(
        caregivers__caregiver=caregiver,
        caregivers__is_active=True
    ).distinct()
    
    # Filtrar por término de búsqueda
    patients = associated_patients.filter(
        Q(name__icontains=search_term) | 
        Q(email__icontains=search_term)
    )[:20]  # Limitar resultados
    
    serializer = PatientSearchSerializer(patients, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsCaregiver])
def caregiver_patients_list(request, caregiver_id):
    """
    Obtener lista de pacientes de un cuidador
    GET /api/caregivers/{caregiver_id}/patients/
    Solo el cuidador autenticado puede ver sus pacientes
    """
    # Verificar que el caregiver_id coincida con el usuario autenticado
    if request.user.id != caregiver_id:
        return Response({
            'error': 'No tienes permiso para ver estos pacientes'
        }, status=status.HTTP_403_FORBIDDEN)
    
    # Verificar que sea un cuidador
    if not request.user.is_caregiver:
        return Response({
            'error': 'Solo los cuidadores pueden ver sus pacientes'
        }, status=status.HTTP_403_FORBIDDEN)
    
    # Obtener pacientes asociados
    relations = CaregiverPatientRelation.objects.filter(
        caregiver_id=caregiver_id,
        is_active=True
    ).select_related('patient')
    
    patients = [relation.patient for relation in relations]
    serializer = PatientSearchSerializer(patients, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsPatientOrCaregiver])
def patient_detail(request, patient_id):
    """
    Obtener detalles de un paciente
    GET /api/patients/{patient_id}/
    Solo el paciente o su cuidador pueden ver
    """
    patient = get_object_or_404(PatientProfile, id=patient_id)
    
    # Verificar permisos
    user = request.user
    
    # El paciente puede ver su propio perfil
    if user.is_patient:
        try:
            if user.patientprofile == patient:
                serializer = PatientProfileSerializer(patient)
                return Response(serializer.data, status=status.HTTP_200_OK)
        except PatientProfile.DoesNotExist:
            pass
    
    # El cuidador puede ver si está asociado
    if user.is_caregiver:
        if CaregiverPatientRelation.objects.filter(
            caregiver=user,
            patient=patient,
            is_active=True
        ).exists():
            serializer = PatientProfileSerializer(patient)
            return Response(serializer.data, status=status.HTTP_200_OK)
    
    return Response({
        'error': 'No tienes permiso para ver este paciente'
    }, status=status.HTTP_403_FORBIDDEN)


@api_view(['POST'])
@permission_classes([IsCaregiver])
def associate_patient(request, caregiver_id, patient_id):
    """
    Asociar un paciente a un cuidador
    POST /api/caregivers/{caregiver_id}/patients/{patient_id}/associate/
    """
    # Verificar que el caregiver_id coincida con el usuario autenticado
    if request.user.id != caregiver_id:
        return Response({
            'error': 'No tienes permiso para realizar esta acción'
        }, status=status.HTTP_403_FORBIDDEN)
    
    # Verificar que sea un cuidador
    if not request.user.is_caregiver:
        return Response({
            'error': 'Solo los cuidadores pueden asociar pacientes'
        }, status=status.HTTP_403_FORBIDDEN)
    
    # Obtener el paciente
    patient = get_object_or_404(PatientProfile, id=patient_id)
    caregiver = request.user
    
    # Verificar si ya existe la relación
    relation, created = CaregiverPatientRelation.objects.get_or_create(
        caregiver=caregiver,
        patient=patient,
        defaults={'is_active': True}
    )
    
    if not created:
        # Si ya existe, reactivarla
        relation.is_active = True
        relation.save()
    
    return Response({
        'message': 'Paciente asociado exitosamente'
    }, status=status.HTTP_201_CREATED)




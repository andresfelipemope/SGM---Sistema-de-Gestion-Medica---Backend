from django.urls import path
from .views import (
    caregiver_patients_list,
    associate_patient
)

urlpatterns = [
    path('<int:caregiver_id>/patients/', caregiver_patients_list, name='caregiver_patients_list'),
    path('<int:caregiver_id>/patients/<int:patient_id>/associate/', associate_patient, name='associate_patient'),
]




from django.urls import path
from .views import (
    patient_search,
    patient_detail,
)
from medicines.views import medicine_list_create
from appointments.views import appointment_list_create

urlpatterns = [
    path('search/', patient_search, name='patient_search'),
    path('<int:patient_id>/', patient_detail, name='patient_detail'),
    # Rutas de medicinas
    path('<int:patient_id>/medicines/', medicine_list_create, name='patient_medicine_list_create'),
    # Rutas de citas
    path('<int:patient_id>/appointments/', appointment_list_create, name='patient_appointment_list_create'),
]


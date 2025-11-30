from django.urls import path
from .views import appointment_list_create, appointment_delete

urlpatterns = [
    path('patients/<int:patient_id>/appointments/', appointment_list_create, name='appointment_list_create'),
    path('<int:appointment_id>/', appointment_delete, name='appointment_delete'),
]




from django.urls import path
from .views import medicine_list_create, medicine_delete

urlpatterns = [
    path('patients/<int:patient_id>/medicines/', medicine_list_create, name='medicine_list_create'),
    path('<int:medicine_id>/', medicine_delete, name='medicine_delete'),
]


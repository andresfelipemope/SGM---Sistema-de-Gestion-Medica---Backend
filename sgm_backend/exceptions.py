"""
Custom exception handler for REST Framework
"""
from rest_framework.views import exception_handler
from rest_framework.response import Response
from django.core.exceptions import ValidationError
from django.http import Http404
from rest_framework import status
import logging

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """
    Custom exception handler that returns errors in Spanish
    """
    response = exception_handler(exc, context)
    
    if response is not None:
        custom_response_data = {
            'error': 'Ha ocurrido un error',
            'details': {}
        }
        
        # Si la respuesta tiene un mensaje de error, usarlo
        if hasattr(response, 'data'):
            if isinstance(response.data, dict):
                if 'detail' in response.data:
                    custom_response_data['error'] = str(response.data['detail'])
                elif 'non_field_errors' in response.data:
                    custom_response_data['error'] = ' '.join(response.data['non_field_errors'])
                else:
                    custom_response_data['error'] = 'Error de validación'
                    custom_response_data['details'] = response.data
            elif isinstance(response.data, list):
                custom_response_data['error'] = ' '.join([str(err) for err in response.data])
            else:
                custom_response_data['error'] = str(response.data)
        
        response.data = custom_response_data
        
    else:
        # Manejar excepciones no capturadas por DRF
        if isinstance(exc, ValidationError):
            custom_response_data = {
                'error': 'Error de validación',
                'details': exc.message_dict if hasattr(exc, 'message_dict') else str(exc)
            }
            response = Response(custom_response_data, status=status.HTTP_400_BAD_REQUEST)
        elif isinstance(exc, Http404):
            custom_response_data = {
                'error': 'Recurso no encontrado'
            }
            response = Response(custom_response_data, status=status.HTTP_404_NOT_FOUND)
        else:
            logger.exception("Unhandled exception occurred")
            custom_response_data = {
                'error': 'Error del servidor'
            }
            response = Response(custom_response_data, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    return response




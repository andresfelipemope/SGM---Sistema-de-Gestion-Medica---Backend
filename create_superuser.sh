#!/bin/bash

# Script para crear superusuario después de ejecutar migraciones

echo "🔐 Creando superusuario para el panel de administración..."
echo ""
echo "⚠️  IMPORTANTE: Asegúrate de haber ejecutado las migraciones primero:"
echo "   python manage.py makemigrations"
echo "   python manage.py migrate"
echo ""

python manage.py createsuperuser



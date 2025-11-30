#!/bin/bash

# Script de configuración inicial del proyecto SGM Backend

echo "🚀 Configurando SGM Backend..."

# Verificar si existe el entorno virtual
if [ ! -d "venv" ]; then
    echo "📦 Creando entorno virtual..."
    python3 -m venv venv
fi

# Activar entorno virtual
echo "🔧 Activando entorno virtual..."
source venv/bin/activate

# Instalar dependencias
echo "📥 Instalando dependencias..."
pip install --upgrade pip
pip install -r requirements.txt

# Verificar si existe el archivo .env
if [ ! -f ".env" ]; then
    echo "📝 Creando archivo .env desde .env.example..."
    cp .env.example .env
    echo "⚠️  Por favor, edita el archivo .env con tus configuraciones"
fi

# Ejecutar migraciones
echo "🗄️  Ejecutando migraciones..."
python manage.py makemigrations
python manage.py migrate

echo ""
echo "✅ Configuración completada!"
echo ""
echo "📋 Próximos pasos:"
echo "   1. (Opcional) Edita el archivo .env con tus configuraciones"
echo "   2. (Opcional) Crea un superusuario para el admin: python manage.py createsuperuser"
echo "   3. Ejecuta el servidor: python manage.py runserver 8000"
echo ""
echo "🌐 El servidor estará disponible en: http://localhost:8000"
echo "📚 Documentación API: http://localhost:8000/api/docs/"


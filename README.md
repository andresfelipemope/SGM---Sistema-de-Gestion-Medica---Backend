# SGM - Sistema de Gestión Médica Backend

Backend completo desarrollado con Django REST Framework para el Sistema de Gestión Médica. Este proyecto proporciona una API REST completa con autenticación JWT para gestionar pacientes, medicinas y citas médicas.

## Características

- ✅ Autenticación JWT (JSON Web Tokens)
- ✅ Gestión de usuarios (Pacientes y Cuidadores)
- ✅ Relación entre cuidadores y pacientes
- ✅ Gestión de medicinas con horarios
- ✅ Gestión de citas médicas
- ✅ Validaciones de fechas y horarios
- ✅ Permisos personalizados por rol
- ✅ Documentación API con Swagger/OpenAPI
- ✅ CORS configurado para frontend React

## Tecnologías Utilizadas

- Django 4.2+
- Django REST Framework
- djangorestframework-simplejwt
- django-cors-headers
- SQLite3 (PostgreSQL opcional para producción)
- drf-spectacular (Swagger/OpenAPI)

## Requisitos Previos

- Python 3.8+
- pip (gestor de paquetes de Python)
- SQLite3 (incluido en Python, no requiere instalación adicional)
- PostgreSQL 12+ (opcional, solo para producción)

## Instalación

### 1. Clonar el repositorio

```bash
git clone <url-del-repositorio>
cd SGM---Sistema-de-Gestion-Medica---Backend
```

### 2. Crear entorno virtual

```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno (Opcional)

El proyecto usa SQLite3 por defecto, que no requiere configuración. Si quieres personalizar otras opciones:

```bash
cp .env.example .env  # Si existe el archivo
```

Editar `.env` con tus configuraciones:

```env
SECRET_KEY=tu-secret-key-aqui
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Variables de PostgreSQL (solo si cambias a PostgreSQL)
# DB_NAME=sgm_db
# DB_USER=postgres
# DB_PASSWORD=tu-password
# DB_HOST=localhost
# DB_PORT=5432
```

### 5. Base de datos

El proyecto está configurado para usar **SQLite3 por defecto**, que es ideal para desarrollo. No requiere configuración adicional. El archivo de base de datos `db.sqlite3` se creará automáticamente cuando ejecutes las migraciones.

#### Opción: PostgreSQL para producción (Opcional)

Si necesitas usar PostgreSQL en producción:

1. Instalar PostgreSQL y crear la base de datos:

```sql
CREATE DATABASE sgm_db;
```

2. En `settings.py`, descomentar la configuración de PostgreSQL y comentar SQLite.

3. Instalar la dependencia:
```bash
pip install psycopg[binary]
```

### 6. Ejecutar migraciones

**⚠️ IMPORTANTE:** Debes ejecutar las migraciones ANTES de crear un superusuario.

```bash
python manage.py makemigrations
python manage.py migrate
```

Esto creará todas las tablas necesarias en la base de datos SQLite, incluyendo la tabla `users`.

### 7. Crear superusuario (Opcional - solo para el panel de administración)

**Nota:** Este paso NO es necesario para que la API funcione. Solo es útil si quieres acceder al panel de administración de Django en `/admin/`.

**⚠️ IMPORTANTE:** Asegúrate de haber ejecutado las migraciones primero (paso 6). Si obtienes el error `no such table: users`, significa que no has ejecutado las migraciones.

Usa el comando personalizado que funciona con email:

```bash
python manage.py createsuperuser
```

El comando te pedirá:
- **Email**: Dirección de correo electrónico (ejemplo: admin@example.com)
- **Password**: Contraseña (mínimo 8 caracteres)
- **Password (again)**: Confirmar contraseña

**Ejemplo de uso:**
```bash
$ python manage.py createsuperuser
Email: admin@example.com
Password: ********
Password (again): ********
Superusuario "admin@example.com" creado exitosamente.
```

**Solución de problemas:**
- Si ves el error `no such table: users`, ejecuta primero: `python manage.py migrate`
- Si el comando no funciona, verifica que estés en el entorno virtual activado

### 8. Ejecutar el servidor

```bash
python manage.py runserver 8000
```

El servidor estará disponible en `http://localhost:8000`

## Estructura del Proyecto

```
sgm_backend/
├── manage.py
├── requirements.txt
├── .env.example
├── README.md
├── sgm_backend/
│   ├── settings.py          # Configuración principal
│   ├── urls.py              # URLs principales
│   ├── exceptions.py        # Manejo de excepciones personalizado
│   └── wsgi.py
├── accounts/
│   ├── models.py            # Modelo User extendido
│   ├── serializers.py       # Serializers de autenticación
│   ├── views.py             # Vistas de auth
│   ├── urls.py              # URLs de autenticación
│   └── permissions.py       # Permisos personalizados
├── patients/
│   ├── models.py            # PatientProfile y CaregiverPatientRelation
│   ├── serializers.py       # Serializers de pacientes
│   ├── views.py             # Vistas de pacientes
│   ├── urls.py              # URLs de pacientes
│   └── caregiver_urls.py    # URLs de cuidadores
├── medicines/
│   ├── models.py            # Modelo Medicine
│   ├── serializers.py       # Serializers de medicinas
│   ├── views.py             # Vistas de medicinas
│   └── urls.py              # URLs de medicinas
└── appointments/
    ├── models.py            # Modelo Appointment
    ├── serializers.py       # Serializers de citas
    ├── views.py             # Vistas de citas
    └── urls.py              # URLs de citas
```

## Endpoints de la API

### Autenticación

- `POST /api/auth/register/` - Registrar nuevo usuario
- `POST /api/auth/login/` - Iniciar sesión
- `POST /api/auth/logout/` - Cerrar sesión
- `GET /api/auth/me/` - Obtener información del usuario autenticado
- `POST /api/auth/token/refresh/` - Refrescar token de acceso

### Pacientes

- `GET /api/patients/search/?q={term}` - Buscar pacientes (solo cuidadores)
- `GET /api/patients/{id}/` - Obtener detalles de un paciente
- `GET /api/caregivers/{id}/patients/` - Listar pacientes de un cuidador
- `POST /api/caregivers/{id}/patients/{patient_id}/associate/` - Asociar paciente

### Medicinas

- `GET /api/patients/{id}/medicines/` - Listar medicinas de un paciente
- `POST /api/patients/{id}/medicines/` - Crear medicina
- `DELETE /api/medicines/{id}/` - Eliminar medicina

### Citas Médicas

- `GET /api/patients/{id}/appointments/` - Listar citas de un paciente
- `POST /api/patients/{id}/appointments/` - Crear cita
- `DELETE /api/appointments/{id}/` - Eliminar cita

### Documentación

- `GET /api/docs/` - Documentación interactiva (Swagger UI)
- `GET /api/schema/` - Esquema OpenAPI

## Ejemplos de Uso

### Registrar un paciente

```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "paciente@example.com",
    "password": "password123",
    "password2": "password123",
    "user_type": "usuario",
    "name": "Juan Pérez",
    "phone": "+1234567890"
  }'
```

### Iniciar sesión

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "paciente@example.com",
    "password": "password123",
    "user_type": "usuario"
  }'
```

### Obtener medicinas de un paciente

```bash
curl -X GET http://localhost:8000/api/patients/1/medicines/ \
  -H "Authorization: Bearer <token>"
```

### Crear una medicina

```bash
curl -X POST http://localhost:8000/api/patients/1/medicines/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Paracetamol",
    "dose": "500mg",
    "start_date": "2024-01-15",
    "end_date": "2024-01-30",
    "times": ["08:00", "20:00"],
    "notes": "Tomar con comida"
  }'
```

## Permisos

El sistema implementa los siguientes permisos personalizados:

- **IsPatientOrCaregiver**: Permite acceso si el usuario es el paciente o un cuidador asociado
- **IsCaregiver**: Solo cuidadores pueden acceder
- **IsOwnerOrCaregiver**: El usuario es dueño del recurso o cuidador del paciente dueño

## Validaciones

### Medicinas

- `start_date` no puede ser anterior a la fecha actual
- `end_date` no puede ser anterior a `start_date`
- `times` debe ser un array no vacío con formato HH:MM

### Citas Médicas

- `date` no puede ser anterior a la fecha actual
- Si `date` es hoy, `time` no puede ser anterior a la hora actual

## Desarrollo

### Crear datos de prueba

Puedes usar el admin de Django para crear datos de prueba:

1. Acceder a `http://localhost:8000/admin/`
2. Usar el superusuario creado
3. Crear usuarios, pacientes, medicinas y citas

### Ejecutar tests (si existen)

```bash
python manage.py test
```

## Producción

Para desplegar en producción:

1. Configurar `DEBUG=False` en `.env`
2. Establecer una `SECRET_KEY` segura
3. Configurar `ALLOWED_HOSTS` correctamente
4. (Opcional) Migrar a PostgreSQL como base de datos para mejor rendimiento
5. Configurar un servidor web (Nginx + Gunicorn)
6. Usar HTTPS

## Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## Licencia

Este proyecto es de código abierto y está disponible bajo la licencia MIT.

## Contacto

Para preguntas o soporte, contacta al equipo de desarrollo.


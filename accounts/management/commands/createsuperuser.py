"""
Comando personalizado para crear superusuarios con email
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError

User = get_user_model()


class Command(BaseCommand):
    help = 'Crea un superusuario usando email en lugar de username'

    def add_arguments(self, parser):
        parser.add_argument(
            '--email',
            type=str,
            help='Email del superusuario',
        )
        parser.add_argument(
            '--password',
            type=str,
            help='Contraseña del superusuario',
        )
        parser.add_argument(
            '--no-input',
            action='store_true',
            help='No solicitar entrada interactiva',
        )

    def handle(self, *args, **options):
        email = options.get('email')
        password = options.get('password')
        no_input = options.get('no_input', False)

        if not no_input:
            # Modo interactivo
            while True:
                if not email:
                    email = input('Email: ')
                
                if not email:
                    self.stdout.write(self.style.ERROR('Error: El email no puede estar vacío.'))
                    email = None
                    continue
                
                # Validar formato de email
                try:
                    User._meta.get_field('email').clean(email, None)
                except ValidationError as e:
                    error_msg = ' '.join(e.messages) if hasattr(e, 'messages') else str(e)
                    self.stdout.write(self.style.ERROR(f'Error: {error_msg}'))
                    email = None
                    continue
                
                # Verificar si el email ya existe
                if User.objects.filter(email=email).exists():
                    self.stdout.write(self.style.ERROR('Error: Ya existe un usuario con ese email.'))
                    email = None
                    continue
                
                break

            while True:
                if not password:
                    password = input('Password: ')
                
                if not password:
                    self.stdout.write(self.style.ERROR('Error: La contraseña no puede estar vacía.'))
                    password = None
                    continue
                
                if len(password) < 8:
                    self.stdout.write(self.style.ERROR('Error: La contraseña debe tener al menos 8 caracteres.'))
                    password = None
                    continue
                
                password_confirm = input('Password (again): ')
                if password != password_confirm:
                    self.stdout.write(self.style.ERROR('Error: Las contraseñas no coinciden.'))
                    password = None
                    continue
                
                break

        if not email or not password:
            self.stdout.write(self.style.ERROR('Error: Email y contraseña son requeridos.'))
            return

        try:
            user = User.objects.create_superuser(
                email=email,
                password=password,
                user_type='cuidador'  # Por defecto, pero puede cambiarse después
            )
            self.stdout.write(
                self.style.SUCCESS(f'Superusuario "{email}" creado exitosamente.')
            )
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Error al crear superusuario: {str(e)}')
            )


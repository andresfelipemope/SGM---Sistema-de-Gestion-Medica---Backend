from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        required=True,
        validators=[validate_password],
        style={'input_type': 'password'}
    )
    password2 = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'},
        label="Confirmar contraseña"
    )
    name = serializers.CharField(write_only=True, required=True, max_length=200)
    phone = serializers.CharField(required=False, allow_blank=True, allow_null=True)
    
    class Meta:
        model = User
        fields = ('email', 'password', 'password2', 'user_type', 'name', 'phone')
        extra_kwargs = {
            'email': {'required': True},
            'user_type': {'required': True},
        }
    
    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Las contraseñas no coinciden"})
        
        if attrs.get('user_type') not in ['usuario', 'cuidador']:
            raise serializers.ValidationError({"user_type": "user_type debe ser 'usuario' o 'cuidador'"})
        
        return attrs
    
    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data.pop('password2')
        name = validated_data.pop('name')
        phone = validated_data.pop('phone', None)
        
        if phone:
            validated_data['phone'] = phone
        
        user = User.objects.create_user(
            email=validated_data['email'],
            password=password,
            user_type=validated_data['user_type'],
            phone=phone
        )
        
        # Si es usuario (paciente), crear el perfil
        if user.user_type == 'usuario':
            from patients.models import PatientProfile
            PatientProfile.objects.create(
                user=user,
                name=name,
                email=user.email
            )
        
        return user


class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField(required=True)
    password = serializers.CharField(
        required=True,
        write_only=True,
        style={'input_type': 'password'}
    )
    user_type = serializers.ChoiceField(
        choices=['usuario', 'cuidador'],
        required=True
    )
    
    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')
        user_type = attrs.get('user_type')
        
        if email and password:
            user = authenticate(request=self.context.get('request'), email=email, password=password)
            
            if not user:
                raise serializers.ValidationError("Credenciales inválidas")
            
            if user.user_type != user_type:
                raise serializers.ValidationError(f"El usuario no es de tipo '{user_type}'")
            
            if not user.is_active:
                raise serializers.ValidationError("Usuario inactivo")
            
            attrs['user'] = user
        else:
            raise serializers.ValidationError("Debe proporcionar email y contraseña")
        
        return attrs


class UserSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    patient = serializers.SerializerMethodField()
    
    class Meta:
        model = User
        fields = ('id', 'email', 'user_type', 'phone', 'name', 'patient', 'created_at')
        read_only_fields = ('id', 'created_at')
    
    def get_name(self, obj):
        """Obtiene el nombre del perfil de paciente si existe"""
        if obj.user_type == 'usuario':
            try:
                from patients.models import PatientProfile
                return obj.patientprofile.name
            except PatientProfile.DoesNotExist:
                return None
        return None
    
    def get_patient(self, obj):
        """Retorna el perfil de paciente si existe"""
        if obj.user_type == 'usuario':
            try:
                from patients.models import PatientProfile
                from patients.serializers import PatientProfileSerializer
                return PatientProfileSerializer(obj.patientprofile).data
            except PatientProfile.DoesNotExist:
                return None
        return None


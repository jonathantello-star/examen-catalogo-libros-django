from rest_framework import serializers
from .models import Autor, Libro
from django.core.files.base import ContentFile
import base64

class AutorSerializer(serializers.ModelSerializer):
    foto = serializers.CharField(required=False, allow_null=True)
    
    class Meta:
        model = Autor
        fields = '__all__'

    def validate_foto(self, value):
        if value and ';base64,' in value:
            format, imgstr = value.split(';base64,')
            ext = format.split('/')[-1]
            return ContentFile(base64.b64decode(imgstr), name=f'autor.{ext}')
        return value

class LibroSerializer(serializers.ModelSerializer):
    portada = serializers.CharField(required=False, allow_null=True)
    
    class Meta:
        model = Libro
        fields = '__all__'

    def validate_portada(self, value):
        if value and ';base64,' in value:
            format, imgstr = value.split(';base64,')
            ext = format.split('/')[-1]
            return ContentFile(base64.b64decode(imgstr), name=f'libro.{ext}')
        return value
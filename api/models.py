from django.db import models

class Autor(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    nacionalidad = models.CharField(max_length=50)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    genero_literario = models.CharField(max_length=100, null=True, blank=True, help_text="Ej: Terror, Novela Histórica...")
    biografia = models.TextField(null=True, blank=True, help_text="Breve reseña del autor")
    foto = models.ImageField(upload_to='autores/', null=True, blank=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    fecha_publicacion = models.IntegerField() 
    genero = models.CharField(max_length=100)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='libros')
    resumen = models.TextField(null=True, blank=True, help_text="Breve resumen del libro")
    portada = models.ImageField(upload_to='libros/', null=True, blank=True)

    def __str__(self):
        return self.titulo
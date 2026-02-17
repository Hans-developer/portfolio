from django.db import models
from django.contrib.auth.models import User 


class Perfil(models.Model):
    nombre = models.CharField(max_length=200)
    telefono = models.CharField(max_length=15)
    email = models.EmailField()
    foto = models.ImageField(upload_to='fotos/')
    bio = models.TextField()



class Projecto(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='projectos/')
    url = models.URLField(blank=True)

    def __str__(self):
        return self.titulo 

    

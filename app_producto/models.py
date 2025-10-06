from django.db import models

# Create your models here.
class Producto(models.Model):
    nombre=models.CharField(max_length=100)
    clasificacion=models.CharField(max_length=25)
    duracion=models.IntegerField()

    # es para el administrador
    def __str__(self):
        return self.nombre
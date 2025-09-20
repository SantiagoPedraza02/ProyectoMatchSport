from django.db import models

# Create your models here.
class Evento(models.Model):
    nombre = models.CharField(max_length=100)
    fecha = models.DateField()
    participantes = models.IntegerField()
    ubicacion = models.CharField(max_length=100)
    precio=models.DecimalField(max_digits=6, decimal_places=2)


    def __str__(self):
        return self.nombre
from django.db import models

class Producto(models.Model):
    nombre = models.CharField(max_length=50)
    precio = models.IntegerField()
    stock = models.IntegerField()
    imagen = models.URLField(blank=True, null=True)
    descripcion = models.TextField(blank=True, null=True)
    categoria = models.CharField(max_length=50, choices=[
        ('aventura', 'Aventura'),
        ('supervivencia', 'Supervivencia'),
        ('simulacion', 'Simulación'),
        ('multijugador', 'Multijugador'),
    ])
      
    def __str__(self):
        return self.nombre
    
    def precio_bodega(self):
        return self.precio * self.stock

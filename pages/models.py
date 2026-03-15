from django.db import models
from ckeditor.fields import RichTextField


class Proyecto(models.Model):

    titulo = models.CharField(max_length=200)

    tipo_madera = models.CharField(max_length=100)

    herramientas = models.CharField(max_length=200)

    descripcion = RichTextField()

    imagen = models.ImageField(upload_to="proyectos/")

    fecha_creacion = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.titulo

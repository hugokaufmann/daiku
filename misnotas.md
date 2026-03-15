## IDEA DE PROYECTO FINAL

quiero un porfolio donde pueda mostrar trabajos de carpintería míos y que tenga un blog integrado
donde los navegantes puedan likear y comentar.



## MODELO DE DATOS
from django.db import models
from django.contrib.auth.models import User

class Proyecto(models.Model):
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    imagen = models.ImageField(upload_to='proyectos/')
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    likes = models.ManyToManyField(User, related_name='proyectos_gustados', blank=True)

    def total_likes(self):
        return self.likes.count()

    def __str__(self):
        return self.titulo


class Comentario(models.Model):
    proyecto = models.ForeignKey(Proyecto, on_delete=models.CASCADE, related_name='comentarios')
    nombre_autor = models.CharField(max_length=100)
    texto = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Comentario de {self.nombre_autor} en {self.proyecto.titulo}'


class EntradaBlog(models.Model):
    titulo = models.CharField(max_length=200)
    contenido = models.TextField()
    imagen = models.ImageField(upload_to='blog/', blank=True, null=True)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    autor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='entradas_blog')

    def __str__(self):
        return self.titulo

## Ejemplo de vistas
from django.shortcuts import render, get_object_or_404, redirect
from .models import Proyecto, Comentario, EntradaBlog

def lista_proyectos(request):
    proyectos = Proyecto.objects.all()
    return render(request, 'proyectos/lista_proyectos.html', {'proyectos': proyectos})

def detalle_proyecto(request, proyecto_id):
    proyecto = get_object_or_404(Proyecto, pk=proyecto_id)
    comentarios = proyecto.comentarios.all()

    if request.method == 'POST':
        nombre_autor = request.POST['nombre_autor']
        texto = request.POST['texto']
        Comentario.objects.create(proyecto=proyecto, nombre_autor=nombre_autor, texto=texto)
        return redirect('detalle_proyecto', proyecto_id=proyecto.id)

    return render(request, 'proyectos/detalle_proyecto.html', {
        'proyecto': proyecto,
        'comentarios': comentarios
    })

def dar_me_gusta_proyecto(request, proyecto_id):
    proyecto = get_object_or_404(Proyecto, pk=proyecto_id)
    if request.user.is_authenticated:
        if request.user in proyecto.likes.all():
            proyecto.likes.remove(request.user)
        else:
            proyecto.likes.add(request.user)
    return redirect('detalle_proyecto', proyecto_id=proyecto.id)


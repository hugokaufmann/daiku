from django.contrib import admin
from .models import Proyecto


class ProyectoAdmin(admin.ModelAdmin):

    list_display = ("titulo", "tipo_madera", "fecha_creacion")

    search_fields = ("titulo", "tipo_madera")


admin.site.register(Proyecto, ProyectoAdmin)

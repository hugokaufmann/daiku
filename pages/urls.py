from django.urls import path
from .views import (
    ProyectoListView,
    ProyectoDetailView,
    ProyectoCreateView,
    ProyectoUpdateView,
    ProyectoDeleteView
)

urlpatterns = [

    path("pages/", ProyectoListView.as_view(), name="pages"),
    path("pages/<int:pk>/", ProyectoDetailView.as_view(), name="detalle"),
    path("pages/create/", ProyectoCreateView.as_view(), name="crear"),
    path("pages/<int:pk>/update/", ProyectoUpdateView.as_view(), name="editar"),
    path("pages/<int:pk>/delete/", ProyectoDeleteView.as_view(), name="borrar"),

]

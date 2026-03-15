from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin

from .models import Proyecto


class ProyectoListView(ListView):

    model = Proyecto
    template_name = "pages_list.html"
    context_object_name = "proyectos"


class ProyectoDetailView(DetailView):

    model = Proyecto
    template_name = "pages_details.html"


class ProyectoCreateView(LoginRequiredMixin, CreateView):

    model = Proyecto
    fields = [
    "titulo",
    "tipo_madera",
    "herramientas",
    "descripcion",
    "imagen"
]

    template_name = "pages_form.html"
    success_url = reverse_lazy("pages")


class ProyectoUpdateView(LoginRequiredMixin, UpdateView):

    model = Proyecto
    fields = "__all__"
    template_name = "pages_form.html"
    success_url = reverse_lazy("pages")


class ProyectoDeleteView(LoginRequiredMixin, DeleteView):

    model = Proyecto
    template_name = "pages_delete.html"
    success_url = reverse_lazy("pages")

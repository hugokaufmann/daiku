from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView
from django.urls import reverse_lazy
from .forms import SignupForm


@login_required
def profile(request):
    return render(request, "profile.html")


class SignupView(CreateView):

    form_class = SignupForm
    template_name = "signup.html"
    success_url = reverse_lazy("login")

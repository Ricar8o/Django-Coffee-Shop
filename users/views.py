from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.urls import reverse_lazy
from django.views import generic
from .forms import CustomLoginForm, CustomRegisterForm

class CustomLoginView(LoginView):
    form_class = CustomLoginForm
    template_name = "users/login.html"


class RegisterView(generic.CreateView):
    form_class = CustomRegisterForm
    template_name = "users/register.html"
    success_url = reverse_lazy("login")
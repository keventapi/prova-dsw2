from django.views.generic import CreateView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse, reverse_lazy
class SignUpView(CreateView):
    template_name = "contas/signup.html"
    form_class = UserCreationForm
    success_url = reverse_lazy("contas:login")

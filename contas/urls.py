from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views
from django.urls import reverse, reverse_lazy
app_name = "contas"

urlpatterns = [
path("login", LoginView.as_view(redirect_authenticated_user=reverse_lazy("projetos:index"), template_name="contas/login.html"), name="login"),
    path("logout", LogoutView.as_view(), name="logout"),
    path("cadastro", views.SignUpView.as_view(), name="cadastro")
]

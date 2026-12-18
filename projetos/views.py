from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render, redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .forms import ProjetoForm, IntegranteFormSet
from .models import Projeto
from django.db import transaction
from django.contrib.auth.mixins import LoginRequiredMixin

from django.core.exceptions import PermissionDenied

class ProjetoListView(ListView):
    template_name = "projetos/index.html"
    model = Projeto
    queryset = Projeto.objects.all()
    context_object_name = "projetos"

class ProjetoDetailView(DetailView):
    template_name = "projetos/projeto_detail.html"
    model=Projeto

class FormSetMixin:
    def get_formset(self):
        if self.request.method == "POST":
            return IntegranteFormSet(self.request.POST, self.request.FILES)
        return IntegranteFormSet()

    def form_valid(self, form):
        with transaction.atomic():
            if form.is_valid():
                instance = form.save(commit=False)
                instance.autor = self.request.user
                formset = self.get_formset()
                formset.instance = instance
                if formset.is_valid():
                    instance.save()
                    formset.save()
                    return reverse("projetos:detalhe", kwargs={"pk": instance.pk})
            return self.form_invalid()
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["formset"] = self.get_formset()
        return context


class ProjetoCreateView(LoginRequiredMixin, FormSetMixin, CreateView):
    template_name = "projetos/projeto_form.html"
    model = Projeto
    form_class = ProjetoForm

class ProjetoUpdateView(FormSetMixin, LoginRequiredMixin, UpdateView):
    template_name = "projetos/projeto_form.html"
    model = Projeto
    form_class = ProjetoForm

    def dispatch(self, request, *args, **kwargs):
        if request.user == self.get_object().autor:
            return super().dispatch(request, *args, **kwargs)
        raise PermissionDenied
    
class ProjetoDeleteView(LoginRequiredMixin, DeleteView):
    template_name = "projetos/projeto_confirm_delete.html"
    success_url = reverse_lazy("projetos:index")
    model = Projeto
    def dispatch(self, request, *args, **kwargs):
        if request.user == self.get_object().autor:
            return super().dispatch(request, *args, **kwargs)
        raise PermissionDenied

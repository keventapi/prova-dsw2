from django import forms
from django.forms import inlineformset_factory
from .models import Integrante, Projeto

class ProjetoForm(forms.ModelForm):
    class Meta:
        model = Projeto
        fields = ["titulo", "resumo", "area", "orientador", "coorientador", "banner"]
        help_texts = {
            "titulo": "O titulo não pode ser escrito em letras maiusculas"
        }


IntegranteFormSet = inlineformset_factory(Projeto, Integrante, fields=["nome", "matricula"], extra=2, min_num=1, validate_min=True)

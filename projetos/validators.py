from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _


def validar_minimo_palavras(value:str):
    words = len(value.split(" "))
    if words < 20:
        raise ValidationError(
            _("O resumo deve ter pelomenos 20 palavras (foram informadas %(value)s)"),
            params={"value": words},
        )


def validar_tamanho_arquivo(value):
    bytes = 1024*1024 * 10
    if value.size > bytes:
        raise ValidationError("O tamanho da imagem não pode ultrapassar 10MBs")
    
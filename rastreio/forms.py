from django import forms

from .models import Encomenda, Movimentacao


class BuscarRastreioForm(forms.Form):
    codigo = forms.CharField(
        label="Codigo de rastreio",
        max_length=30,
        widget=forms.TextInput(
            attrs={
                "class": "form-control form-control-lg",
                "placeholder": "Ex: BR123456789",
            }
        ),
    )


class EncomendaForm(forms.ModelForm):
    class Meta:
        model = Encomenda
        fields = ["codigo_rastreio", "descricao", "destinatario", "data_envio", "status"]
        widgets = {
            "codigo_rastreio": forms.TextInput(attrs={"class": "form-control"}),
            "descricao": forms.TextInput(attrs={"class": "form-control"}),
            "destinatario": forms.TextInput(attrs={"class": "form-control"}),
            "data_envio": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
            "status": forms.Select(attrs={"class": "form-select"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["data_envio"].input_formats = ["%Y-%m-%dT%H:%M"]


class MovimentacaoForm(forms.ModelForm):
    class Meta:
        model = Movimentacao
        fields = ["encomenda", "local", "status"]
        widgets = {
            "encomenda": forms.Select(attrs={"class": "form-select"}),
            "local": forms.TextInput(attrs={"class": "form-control"}),
            "status": forms.TextInput(
                attrs={"class": "form-control", "placeholder": "Ex: Em transito para o centro local"}
            ),
        }

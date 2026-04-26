from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BuscarRastreioForm, EncomendaForm, MovimentacaoForm
from .models import Encomenda


def home(request):
    form = BuscarRastreioForm(request.GET or None)
    if request.GET.get("codigo") and form.is_valid():
        codigo = form.cleaned_data["codigo"].strip().upper()
        return redirect("resultado_rastreio", codigo=codigo)
    return render(request, "rastreio/home.html", {"form": form})


def resultado_rastreio(request, codigo):
    encomenda = Encomenda.objects.filter(codigo_rastreio__iexact=codigo).first()
    if not encomenda:
        messages.error(request, "Codigo de rastreio nao encontrado.")
        return redirect("home")

    movimentacoes = encomenda.movimentacoes.all()
    return render(
        request,
        "rastreio/resultado.html",
        {"encomenda": encomenda, "movimentacoes": movimentacoes},
    )


class UsuarioLoginView(LoginView):
    template_name = "rastreio/login.html"
    redirect_authenticated_user = True

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.fields["username"].widget.attrs.update(
            {"class": "form-control", "placeholder": "Digite seu usuario"}
        )
        form.fields["password"].widget.attrs.update(
            {"class": "form-control", "placeholder": "Digite sua senha"}
        )
        return form


class UsuarioLogoutView(LogoutView):
    next_page = "home"


@login_required
def dashboard(request):
    encomendas = Encomenda.objects.prefetch_related("movimentacoes").all()
    return render(request, "rastreio/dashboard.html", {"encomendas": encomendas})


@login_required
def criar_encomenda(request):
    if request.method == "POST":
        form = EncomendaForm(request.POST)
        if form.is_valid():
            encomenda = form.save()
            messages.success(
                request,
                f"Encomenda {encomenda.codigo_rastreio} cadastrada com sucesso.",
            )
            return redirect("dashboard")
    else:
        form = EncomendaForm()
    return render(request, "rastreio/criar_encomenda.html", {"form": form})


@login_required
def adicionar_movimentacao(request, encomenda_id=None):
    initial = {}
    encomenda = None
    if encomenda_id:
        encomenda = get_object_or_404(Encomenda, pk=encomenda_id)
        initial["encomenda"] = encomenda

    if request.method == "POST":
        form = MovimentacaoForm(request.POST, initial=initial)
        if form.is_valid():
            movimentacao = form.save()
            novo_status = request.POST.get("novo_status")
            if novo_status in Encomenda.Status.values:
                movimentacao.encomenda.status = novo_status
                movimentacao.encomenda.save(update_fields=["status"])
            messages.success(request, "Movimentacao adicionada com sucesso.")
            return redirect("dashboard")
    else:
        form = MovimentacaoForm(initial=initial)

    return render(
        request,
        "rastreio/adicionar_movimentacao.html",
        {"form": form, "encomenda": encomenda, "status_choices": Encomenda.Status.choices},
    )

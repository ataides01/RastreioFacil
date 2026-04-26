from django.urls import path

from .views import (
    UsuarioLoginView,
    UsuarioLogoutView,
    adicionar_movimentacao,
    criar_encomenda,
    dashboard,
    home,
    resultado_rastreio,
)

urlpatterns = [
    path("", home, name="home"),
    path("rastreio/<str:codigo>/", resultado_rastreio, name="resultado_rastreio"),
    path("login/", UsuarioLoginView.as_view(), name="login"),
    path("logout/", UsuarioLogoutView.as_view(), name="logout"),
    path("dashboard/", dashboard, name="dashboard"),
    path("dashboard/encomendas/nova/", criar_encomenda, name="criar_encomenda"),
    path("dashboard/movimentacoes/nova/", adicionar_movimentacao, name="adicionar_movimentacao"),
    path(
        "dashboard/movimentacoes/nova/<int:encomenda_id>/",
        adicionar_movimentacao,
        name="adicionar_movimentacao_encomenda",
    ),
]

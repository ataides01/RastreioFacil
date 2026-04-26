from django.contrib import admin
from .models import Encomenda, Movimentacao


class MovimentacaoInline(admin.TabularInline):
    model = Movimentacao
    extra = 0
    readonly_fields = ("data",)


@admin.register(Encomenda)
class EncomendaAdmin(admin.ModelAdmin):
    list_display = ("codigo_rastreio", "destinatario", "status", "data_envio")
    list_filter = ("status", "data_envio")
    search_fields = ("codigo_rastreio", "destinatario", "descricao")
    inlines = [MovimentacaoInline]


@admin.register(Movimentacao)
class MovimentacaoAdmin(admin.ModelAdmin):
    list_display = ("encomenda", "local", "status", "data")
    list_filter = ("data",)
    search_fields = ("encomenda__codigo_rastreio", "local", "status")

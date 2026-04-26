from django.db import models
from django.utils import timezone


class Encomenda(models.Model):
    class Status(models.TextChoices):
        POSTADO = "POSTADO", "Postado"
        TRANSITO = "TRANSITO", "Em transito"
        SAIU_ENTREGA = "SAIU_ENTREGA", "Saiu para entrega"
        ENTREGUE = "ENTREGUE", "Entregue"

    codigo_rastreio = models.CharField("Codigo de rastreio", max_length=30, unique=True)
    descricao = models.CharField(max_length=120)
    destinatario = models.CharField(max_length=120)
    data_envio = models.DateTimeField(default=timezone.now)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.POSTADO)

    class Meta:
        ordering = ["-data_envio"]
        verbose_name = "Encomenda"
        verbose_name_plural = "Encomendas"

    def __str__(self):
        return f"{self.codigo_rastreio} - {self.destinatario}"


class Movimentacao(models.Model):
    encomenda = models.ForeignKey(
        Encomenda,
        on_delete=models.CASCADE,
        related_name="movimentacoes",
    )
    local = models.CharField(max_length=120)
    status = models.CharField(max_length=100)
    data = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-data"]
        verbose_name = "Movimentacao"
        verbose_name_plural = "Movimentacoes"

    def __str__(self):
        return f"{self.encomenda.codigo_rastreio} - {self.status}"

from django.db import models
from django.conf import settings
from django.utils import timezone

class Area(models.Model):
    nombre = models.CharField(max_length=100)
    coordinador = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='areas_coordinadas')
    extension = models.CharField(max_length=10, blank=True)
    numero_colaboradores = models.IntegerField(default=0)

    def __str__(self):
        return self.nombre

class Ticket(models.Model):
    SIZE_CHOICES = (
        ('PEQUEÑO', 'Pequeño'),
        ('MEDIANO', 'Mediano'),
        ('GRANDE', 'Grande'),
    )
    PRIORITY_CHOICES = (
        ('BAJA', 'Baja'),
        ('MEDIA', 'Media'),
        ('ALTA', 'Alta'),
    )
    STATUS_CHOICES = (
        ('PENDIENTE', 'Pendiente'),
        ('EN_PROCESO', 'En Proceso'),
        ('COMPLETADO', 'Completado'),
    )

    folio_proyecto = models.CharField(max_length=20, unique=True, help_text="Ej: PRJ-24-1")
    solicitud = models.CharField(max_length=200)
    tamano = models.CharField(max_length=10, choices=SIZE_CHOICES, default='MEDIANO')
    nombre_solicitud = models.CharField(max_length=200)
    recursos_links = models.TextField(blank=True, help_text="Links o recursos relacionados")
    fecha_solicitud = models.DateTimeField(default=timezone.now)
    solicitante = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='tickets_solicitados')
    prioridad = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='MEDIA')
    asignado_a = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets_asignados')
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='PENDIENTE')
    area = models.ForeignKey(Area, on_delete=models.CASCADE, related_name='tickets')

    @property
    def dias_transcurridos(self):
        delta = timezone.now() - self.fecha_solicitud
        return delta.days

    def __str__(self):
        return f"{self.folio_proyecto} - {self.nombre_solicitud}"

class TicketHistory(models.Model):
    ticket = models.ForeignKey(Ticket, on_delete=models.CASCADE, related_name='historial')
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    mensaje = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Historial de Tickets"

    def __str__(self):
        return f"Historial {self.ticket.folio_proyecto} - {self.fecha.strftime('%d/%m/%Y %H:%M')}"

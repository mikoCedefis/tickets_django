from django.contrib import admin
from .models import Area, Ticket, TicketHistory

class TicketHistoryInline(admin.TabularInline):
    model = TicketHistory
    extra = 0
    readonly_fields = ('fecha', 'usuario', 'mensaje')

@admin.register(Area)
class AreaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'coordinador', 'extension', 'numero_colaboradores')
    search_fields = ('nombre',)

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('folio_proyecto', 'nombre_solicitud', 'area', 'solicitante', 'asignado_a', 'status', 'prioridad', 'fecha_solicitud')
    list_filter = ('status', 'prioridad', 'area')
    search_fields = ('folio_proyecto', 'nombre_solicitud', 'solicitud')
    raw_id_fields = ('solicitante', 'asignado_a')
    inlines = [TicketHistoryInline]

@admin.register(TicketHistory)
class TicketHistoryAdmin(admin.ModelAdmin):
    list_display = ('ticket', 'usuario', 'fecha', 'mensaje')
    list_filter = ('fecha',)

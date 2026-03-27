from tickets.models import Ticket

def total_tickets_context(request):
    """
    Provee el conteo de tickets pendientes en todo el sistema.
    """
    total_pendientes = 0
    if request.user.is_authenticated:
        total_pendientes = Ticket.objects.filter(status='PENDIENTE').count()
    
    return {
        'total_pendientes_global': total_pendientes
    }

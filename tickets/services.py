from django.core.mail import send_mail
from django.conf import settings
from .models import Ticket

def enviar_notificacion_ticket(ticket, tipo_evento, mensaje_extra=""):
    """
    Simula el envío de correos para diferentes eventos de un ticket.
    Tipos de evento: 'CREACION', 'ASIGNACION', 'CAMBIO_ESTADO', 'COMENTARIO'
    """
    subject = f"[{tipo_evento}] Ticket {ticket.folio_proyecto}: {ticket.nombre_solicitud}"
    
    recipients = [ticket.solicitante.email]
    if ticket.asignado_a:
        recipients.append(ticket.asignado_a.email)
    
    # Agregar el coordinador del área a las notificaciones
    if ticket.area.coordinador:
        recipients.append(ticket.area.coordinador.email)

    body = f"""
    Evento: {tipo_evento}
    Ticket: {ticket.folio_proyecto}
    Solicitud: {ticket.solicitud}
    Estado: {ticket.get_status_display()}
    Prioridad: {ticket.get_prioridad_display()}
    
    {mensaje_extra}
    
    Puedes ver más detalles en el sistema.
    """

    try:
        # Enviar correo (en desarrollo se puede usar console backend)
        send_mail(
            subject,
            body,
            settings.DEFAULT_FROM_EMAIL,
            list(set(recipients)), # Emails únicos
            fail_silently=True,
        )
        return True
    except Exception as e:
        print(f"Error enviando correo: {e}")
        return False

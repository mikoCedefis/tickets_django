from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from tickets.models import Area, Ticket, TicketHistory
from tickets.forms import TicketCreateForm
from tickets.services import enviar_notificacion_ticket

@login_required
def dashboard_view(request):
    # 1. Manejo del formulario de creación (Modal)
    form = TicketCreateForm()
    if request.method == 'POST':
        form = TicketCreateForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.solicitante = request.user
            ticket.save()
            
            # Historial y Notificación
            TicketHistory.objects.create(
                ticket=ticket,
                usuario=request.user,
                mensaje="Ticket creado desde el Dashboard."
            )
            enviar_notificacion_ticket(ticket, 'CREACION')
            
            return redirect('dashboard')

    # 2. Áreas con agregaciones
    areas = Area.objects.annotate(
        total=Count('tickets'),
        pendientes=Count('tickets', filter=Q(tickets__status='PENDIENTE')),
        proceso=Count('tickets', filter=Q(tickets__status='EN_PROCESO'))
    ).order_by('nombre')

    # 3. Filtrado opcional por área
    area_id = request.GET.get('area')
    tickets_qs = Ticket.objects.all().order_by('-fecha_solicitud')
    
    if area_id:
        tickets_qs = tickets_qs.filter(area_id=area_id)
    
    # 4. Últimos 10 tickets
    ultimos_tickets = tickets_qs[:10]

    context = {
        'areas': areas,
        'tickets': ultimos_tickets,
        'area_seleccionada': int(area_id) if area_id and area_id.isdigit() else None,
        'form': form, # Pasamos el formulario al context
    }
    return render(request, 'core/dashboard.html', context)

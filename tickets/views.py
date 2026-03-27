from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.utils import timezone
from .models import Ticket, Area, TicketHistory
from .forms import TicketCreateForm, TicketAssignForm, TicketStatusForm
from .services import enviar_notificacion_ticket

class ListaTicketsView(LoginRequiredMixin, ListView):
    model = Ticket
    template_name = 'tickets/ticket_list.html'
    context_object_name = 'tickets'

    def get_queryset(self):
        queryset = super().get_queryset()
        area_id = self.request.GET.get('area')
        if area_id:
            queryset = queryset.filter(area_id=area_id)
        return queryset.order_by('-fecha_solicitud')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['areas'] = Area.objects.all()
        context['form'] = TicketCreateForm() # Para el modal
        return context

class CrearTicketView(LoginRequiredMixin, CreateView):
    model = Ticket
    form_class = TicketCreateForm
    template_name = 'tickets/ticket_form.html'
    success_url = reverse_lazy('tickets:lista')

    def form_valid(self, form):
        form.instance.solicitante = self.request.user
        response = super().form_valid(form)
        
        # Historial
        TicketHistory.objects.create(
            ticket=self.object,
            usuario=self.request.user,
            mensaje="Ticket creado."
        )
        
        # Notificación
        enviar_notificacion_ticket(self.object, 'CREACION')
        
        return response

class AsignarTicketView(LoginRequiredMixin, UpdateView):
    model = Ticket
    form_class = TicketAssignForm
    template_name = 'tickets/ticket_assign.html' # O simplemente un modal
    success_url = reverse_lazy('tickets:lista')

    def form_valid(self, form):
        response = super().form_valid(form)
        
        # Historial
        mensaje = f"Ticket asignado a {self.object.asignado_a.get_full_name()}."
        TicketHistory.objects.create(
            ticket=self.object,
            usuario=self.request.user,
            mensaje=mensaje
        )
        
        # Notificación
        enviar_notificacion_ticket(self.object, 'ASIGNACION', mensaje)
        
        return response

class CambiarEstadoView(LoginRequiredMixin, UpdateView):
    model = Ticket
    form_class = TicketStatusForm
    template_name = 'tickets/ticket_status.html'
    success_url = reverse_lazy('tickets:lista')

    def form_valid(self, form):
        response = super().form_valid(form)
        
        # Historial
        mensaje = f"Estado cambiado a {self.object.get_status_display()}."
        TicketHistory.objects.create(
            ticket=self.object,
            usuario=self.request.user,
            mensaje=mensaje
        )
        
        # Notificación
        enviar_notificacion_ticket(self.object, 'CAMBIO_ESTADO', mensaje)
        
        return response

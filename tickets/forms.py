from django import forms
from .models import Ticket

class TicketCreateForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['folio_proyecto', 'solicitud', 'tamano', 'nombre_solicitud', 'recursos_links', 'prioridad', 'area']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update({'class': 'form-control'})

class TicketAssignForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['asignado_a']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['asignado_a'].widget.attrs.update({'class': 'form-select'})

class TicketStatusForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ['status']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['status'].widget.attrs.update({'class': 'form-select'})

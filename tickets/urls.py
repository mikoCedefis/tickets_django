from django.urls import path
from . import views

app_name = 'tickets'

urlpatterns = [
    path('', views.ListaTicketsView.as_view(), name='lista'),
    path('crear/', views.CrearTicketView.as_view(), name='crear'),
    path('<int:pk>/asignar/', views.AsignarTicketView.as_view(), name='asignar'),
    path('<int:pk>/estado/', views.CambiarEstadoView.as_view(), name='cambiar_estado'),
]

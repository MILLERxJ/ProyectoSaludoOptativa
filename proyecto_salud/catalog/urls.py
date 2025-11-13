# catalog/urls.py
from django.contrib import admin
from django.shortcuts import redirect
from django.urls import path
from . import views

app_name = 'catalog'

urlpatterns = [
    path('', lambda request: redirect('/pacientes/')),
    path('pacientes/', views.PacienteListView.as_view(), name='paciente_list'),
    path('nuevo/', views.PacienteCreateView.as_view(), name='paciente_create'),
    path('<str:pk>/', views.PacienteDetailView.as_view(), name='paciente_detail'),
    path('<str:pk>/editar/', views.PacienteUpdateView.as_view(), name='paciente_update'),
    path('<str:pk>/eliminar/', views.PacienteDeleteView.as_view(), name='paciente_delete'),
    path('api/municipios/', views.GetMunicipiosView.as_view(), name='api_municipios'),
    path('api/ocupaciones/', views.GetOcupacionesView.as_view(), name='api_ocupaciones'),
]

# catalog/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from django.views import View
from django.views.generic import ListView, CreateView, UpdateView, DeleteView, DetailView
from django.urls import reverse_lazy
from django.db.models import Q
from .models import (
    Paciente, TipoDocumentoPaciente, PertenenciaEtnica, Comunidad,
    MunicipioResidenciaActual, OcupacionPaciente, PrestadorServicio,
    NacionalidadPaciente, DiscapacidadPaciente, VoluntadAnticipada,
    OposicionPresuncionDonacion, ContactoServicioSalud, DiagnosticoIngreso,
    Paises, CategoriaDiscapacidad, CIE10, EnfermedadHuerfana
)
from .forms import PacienteForm

class PacienteListView(ListView):
    model = Paciente
    template_name = 'catalog/paciente_list.html'  # ← CORREGIDO
    context_object_name = 'pacientes'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        search_query = self.request.GET.get('search', '')
        if search_query:
            queryset = queryset.filter(
                Q(primerNombre__icontains=search_query) |
                Q(primerApellido__icontains=search_query) |
                Q(documentoComp__icontains=search_query)
            )
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_query'] = self.request.GET.get('search', '')
        return context

class PacienteCreateView(CreateView):
    model = Paciente
    form_class = PacienteForm
    template_name = 'catalog/paciente_form.html'  # ← CORREGIDO
    success_url = reverse_lazy('catalog:paciente_list')  # ← CORREGIDO

    def form_valid(self, form):
        response = super().form_valid(form)
        return response

class PacienteUpdateView(UpdateView):
    model = Paciente
    form_class = PacienteForm
    template_name = 'catalog/paciente_form.html'  # ← CORREGIDO
    success_url = reverse_lazy('catalog:paciente_list')  # ← CORREGIDO

class PacienteDetailView(DetailView):
    model = Paciente
    template_name = 'catalog/paciente_detail.html'  # ← CORREGIDO
    context_object_name = 'catalog'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        paciente = self.object

        # Obtener datos relacionados
        context['nacionalidades'] = NacionalidadPaciente.objects.filter(documentoComp=paciente)
        context['discapacidades'] = DiscapacidadPaciente.objects.filter(documentoComp=paciente)
        context['voluntades'] = VoluntadAnticipada.objects.filter(documentoComp=paciente)
        context['oposiciones'] = OposicionPresuncionDonacion.objects.filter(documentoComp=paciente)
        context['contactos'] = ContactoServicioSalud.objects.filter(documentoComp=paciente)

        return context

class PacienteDeleteView(DeleteView):
    model = Paciente
    template_name = 'catalog/paciente_confirm_delete.html'  # ← CORREGIDO
    success_url = reverse_lazy('catalog:paciente_list')  # ← CORREGIDO


class GetMunicipiosView(View):
    def get(self, request, *args, **kwargs):
        search = request.GET.get('search', '')
        municipios = MunicipioResidenciaActual.objects.filter(
            nombreMunicipioActual__icontains=search
        )[:10]
        data = [{'id': m.codigoMunicipioActual, 'text': m.nombreMunicipioActual}
                for m in municipios]
        return JsonResponse(data, safe=False)

class GetOcupacionesView(View):
    def get(self, request, *args, **kwargs):
        search = request.GET.get('search', '')
        ocupaciones = OcupacionPaciente.objects.filter(
            nombreOcupacion__icontains=search
        )[:10]
        data = [{'id': o.codigoOcupacion, 'text': o.nombreOcupacion}
                for o in ocupaciones]
        return JsonResponse(data, safe=False)  # ← CORREGIDO (cerré el paréntesis)
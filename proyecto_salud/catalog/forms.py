from django import forms
from .models import Paciente, NacionalidadPaciente, DiscapacidadPaciente, Paises, CategoriaDiscapacidad


class PacienteForm(forms.ModelForm):
    # Campos adicionales para relaciones ManyToMany
    nacionalidades = forms.ModelMultipleChoiceField(
        queryset=Paises.objects.all(),
        required=False,
        widget=forms.SelectMultiple(attrs={'class': 'form-select'})
    )

    discapacidades = forms.ModelMultipleChoiceField(
        queryset=CategoriaDiscapacidad.objects.all(),
        required=False,
        widget=forms.SelectMultiple(attrs={'class': 'form-select'})
    )

    class Meta:
        model = Paciente
        fields = [
            'documentoComp', 'tipoDocumento', 'primerNombre', 'segundoNombre',
            'primerApellido', 'segundoApellido', 'fechaNacimiento', 'sexoBiologico',
            'identidadGenero', 'idEtnia', 'idComunidad', 'codigoMunicipioActual',
            'codigoOcupacion', 'codigoEntidad'
        ]
        widgets = {
            'documentoComp': forms.TextInput(attrs={'class': 'form-input'}),
            'tipoDocumento': forms.Select(attrs={'class': 'form-select'}),
            'primerNombre': forms.TextInput(attrs={'class': 'form-input'}),
            'segundoNombre': forms.TextInput(attrs={'class': 'form-input'}),
            'primerApellido': forms.TextInput(attrs={'class': 'form-input'}),
            'segundoApellido': forms.TextInput(attrs={'class': 'form-input'}),
            'fechaNacimiento': forms.DateInput(attrs={'class': 'form-input', 'type': 'date'}),
            'sexoBiologico': forms.Select(attrs={'class': 'form-select'}),
            'identidadGenero': forms.Select(attrs={'class': 'form-select'}),
            'idEtnia': forms.Select(attrs={'class': 'form-select'}),
            'idComunidad': forms.Select(attrs={'class': 'form-select'}),
            'codigoMunicipioActual': forms.Select(attrs={'class': 'form-select'}),
            'codigoOcupacion': forms.Select(attrs={'class': 'form-select'}),
            'codigoEntidad': forms.Select(attrs={'class': 'form-select'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            self.fields['nacionalidades'].initial = self.instance.nacionalidadpaciente_set.all().values_list(
                'codigoPais', flat=True)
            self.fields['discapacidades'].initial = self.instance.discapacidadpaciente_set.all().values_list(
                'codigoDiscapacidad', flat=True)

    def save(self, commit=True):
        paciente = super().save(commit=commit)

        if commit:
            # Guardar nacionalidades
            NacionalidadPaciente.objects.filter(documentoComp=paciente).delete()
            for pais in self.cleaned_data['nacionalidades']:
                NacionalidadPaciente.objects.create(documentoComp=paciente, codigoPais=pais)

            # Guardar discapacidades
            DiscapacidadPaciente.objects.filter(documentoComp=paciente).delete()
            for discapacidad in self.cleaned_data['discapacidades']:
                DiscapacidadPaciente.objects.create(documentoComp=paciente, codigoDiscapacidad=discapacidad)

        return paciente
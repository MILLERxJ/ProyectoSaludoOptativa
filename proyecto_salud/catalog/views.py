from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt

@csrf_exempt  # Solo para ejemplo, en producción siempre usa protección CSRF
def vista_post(request):
    if request.method == 'POST':
        nombre = request.POST.get('nombre', 'Anónimo')
        return HttpResponse(f"Formulario enviado. ¡Gracias, {nombre}!")
    return HttpResponse("Esta vista espera una solicitud POST.")
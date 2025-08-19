from django.core.mail import send_mail
from django.conf import settings
from .models import Carrera, Estudiante, Curso, Matricula

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

from django.core.serializers.json import DjangoJSONEncoder
from django.http import JsonResponse
import json
from django.http import HttpResponse

def login_view(request):
    if request.method == 'POST':
        usuario = request.POST['username']
        clave = request.POST['password']
        user = authenticate(request, username=usuario, password=clave)
        if user is not None:
            login(request, user)
            return redirect('inicio')  # o a la página principal del sistema
        else:
            messages.error(request, 'Usuario o contraseña incorrectos')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')


def formularioContacto(request):
    return render(request, "formularioContacto.html")

def contactar(request):
    if request.method=="POST":
        asunto = request.POST["txtAsunto"]
        mensaje = request.POST["txtMensaje"] + " / Email: " + request.POST["txtEmail"]
        email_desde = settings.EMAIL_HOST_USER
        email_para = ["wacuentansemi@gmail.com"]
        send_mail(asunto, mensaje,email_desde, email_para, fail_silently= False)
        return render(request, "contactoExitoso.html")
    return render(request, "formularioContacto.html")

# Crear Carrera
def registrarCarrera(request):
    if request.method == "POST":
        Carrera.objects.create(
            codigo=request.POST["codigo"],
            nombre=request.POST["nombre"],
            duracion=request.POST["duracion"]
        )
        #return render(request, "contactoExitoso.html")
    carreras = Carrera.objects.all()
    return render(request, "formularioCarrera.html", {'carreras': carreras})



# Crear Estudiante
def registrarEstudiante(request):
    if request.method == "POST":
        Estudiante.objects.create(
            dni=request.POST["dni"],
            apellidoPaterno=request.POST["apellidoPaterno"],
            apellidoMaterno=request.POST["apellidoMaterno"],
            nombres=request.POST["nombres"],
            fechaNacimiento=request.POST["fechaNacimiento"],
            sexo=request.POST["sexo"],
            carrera=Carrera.objects.get(codigo=request.POST["carrera"]),
            vigencia="vigencia" in request.POST
        )
        #return render(request, "contactoExitoso.html")
    return render(request, "formularioEstudiante.html")



# Crear Curso
def registrarCurso(request):
    if request.method == "POST":
        Curso.objects.create(
            codigo=request.POST["codigo"],
            nombre=request.POST["nombre"],
            creditos=request.POST["creditos"],
            docente=request.POST["docente"]
        )
        #return render(request, "contactoExitoso.html")
    cursos = Curso.objects.all()
    return render(request, "formularioCurso.html", {'cursos': cursos})



# Crear Matrícula
def registrarMatricula(request):
    if request.method == "POST":
        Matricula.objects.create(
            estudiante=Estudiante.objects.get(dni=request.POST["estudiante"]),
            curso=Curso.objects.get(codigo=request.POST["curso"])
        )
        #return render(request, "contactoExitoso.html")

    estudiantes = Estudiante.objects.filter(vigencia=True)
    cursos = Curso.objects.all()
    return render(request, "formularioMatricula.html", {
        'estudiantes': estudiantes,
        'cursos': cursos
    })

#buscar estudiante y curso
def buscar_estudiante(request):
    dni = request.GET.get('dni')
    estudiante = Estudiante.objects.filter(dni=dni).first()
    if estudiante:
        return JsonResponse({'nombre': estudiante.nombres})
    return JsonResponse({'nombre': ''})

def buscar_curso(request):
    codigo = request.GET.get('codigo')
    curso = Curso.objects.filter(codigo=codigo).first()
    if curso:
        return JsonResponse({'nombre': curso.nombre})
    return JsonResponse({'nombre': ''})
    
# Autocmpletar los campos de estudiante y curso para matricula
def obtener_estudiante_por_dni(request):
    dni = request.GET.get('dni')
    try:
        estudiante = Estudiante.objects.get(dni=dni)
        data = {
            'nombre': estudiante.nombres,
            'apellidoPaterno': estudiante.apellidoPaterno,
            'apellidoMaterno': estudiante.apellidoMaterno,
            'carrera': estudiante.carrera.nombre,
        }
    except Estudiante.DoesNotExist:
        data = {'error': 'Estudiante no encontrado'}
    return JsonResponse(data)


def obtener_curso_por_codigo(request):
    codigo = request.GET.get('codigo')
    try:
        curso = Curso.objects.get(codigo=codigo)
        data = {
            'nombre': curso.nombre,
            'creditos': curso.creditos,
            'docente': curso.docente,
        }
    except Curso.DoesNotExist:
        data = {'error': 'Curso no encontrado'}
    return JsonResponse(data)


#login
from django.contrib.auth.decorators import login_required

@login_required
def pagina_inicio(request):
    return render(request, 'pagina_inicio.html')

from django.contrib.auth.forms import UserCreationForm

def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cuenta creada con éxito. Ahora puedes iniciar sesión.')
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registro.html', {'form': form})
from django.urls import path
from . import views
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('', views.pagina_inicio, name='inicio'),
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('registro/', views.registro, name='registro'),
    path('logout/', LogoutView.as_view(), name='logout'),

    path('carreras/', views.registrarCarrera, name='carrera'),
    path('estudiantes/', views.registrarEstudiante, name='estudiante'),
    path('cursos/', views.registrarCurso, name='curso'),
    path('matriculas/', views.registrarMatricula, name='matricula'),

    path('buscar-estudiante/', views.buscar_estudiante, name='buscar_estudiante'),
    path('buscar-curso/', views.buscar_curso, name='buscar_curso'),


    path('ajax/estudiante/', views.obtener_estudiante_por_dni, name='ajax_estudiante'),
    path('ajax/curso/', views.obtener_curso_por_codigo, name='ajax_curso'),

]

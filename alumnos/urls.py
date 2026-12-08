from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # CRUD de alumnos
    path('', views.alumno_list, name='alumno_list'),
    path('nuevo/', views.create_alumno, name='create_alumno'),
    path('editar/<int:pk>/', views.update_alumno, name='update_alumno'),
    path('eliminar/<int:pk>/', views.delete_alumno, name='delete_alumno'),
    path('pdf/', views.generar_pdf_alumno, name='generar_pdf_alumno'),

    # Login y Logout
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html'
        ),
        name='login'
    ),
    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

    # Registro de usuarios
    path('register/', views.register, name='register'),
]

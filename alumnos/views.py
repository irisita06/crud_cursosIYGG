import datetime
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import logout
from django.db.models import Q
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

from .models import Alumno
from .forms import AlumnoForm, RegistroForm


def index(request):
    return render(request, 'alumnos/index.html')


def _filtrar_alumnos(query):
    if not query:
        return Alumno.objects.all()
    filtros = (
        Q(nombre__icontains=query)
        | Q(apellidos__icontains=query)
        | Q(fecha_nac__icontains=query)
    )
    if query.isdigit() and len(query) == 4:
        filtros |= Q(fecha_nac__year=int(query))
    return Alumno.objects.filter(filtros)


def alumno_list(request):
    query = request.GET.get("q", "").strip()
    alumnos = _filtrar_alumnos(query)
    return render(request, 'alumnos/alumno_list.html', {'alumnos': alumnos})


def create_alumno(request):
    if request.method == 'POST':
        form = AlumnoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('alumno_list')
    else:
        form = AlumnoForm()
    return render(request, 'alumnos/alumno_form.html', {'form': form, 'titulo': 'Crear alumno'})


def update_alumno(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    if request.method == 'POST':
        form = AlumnoForm(request.POST, instance=alumno)
        if form.is_valid():
            form.save()
            return redirect('alumno_list')
    else:
        form = AlumnoForm(instance=alumno)
    return render(request, 'alumnos/alumno_form.html', {'form': form, 'titulo': 'Editar alumno'})


def delete_alumno(request, pk):
    alumno = get_object_or_404(Alumno, pk=pk)
    if request.method == 'POST':
        alumno.delete()
        return redirect('alumno_list')
    return render(request, 'alumnos/alumno_confirm_delete.html', {'alumno': alumno})


def generar_pdf_alumno(request):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'inline; filename="alumnos.pdf"'
    pdf = canvas.Canvas(response, pagesize=letter)
    pdf.setTitle("Reporte de Alumnos")

    width, height = letter
    pdf.drawString(100, height - 50, "Reporte de Alumnos")

    encabezados = ["Nombre", "Apellidos", "Fecha de Nac."]
    x_inicial = 100
    y = height - 80
    for i, encabezado in enumerate(encabezados):
        pdf.drawString(x_inicial + i * 150, y, encabezado)

    y -= 10
    pdf.line(100, y, width - 100, y)

    y -= 20
    query = request.GET.get("q", "").strip()
    alumnos = _filtrar_alumnos(query)

    for alumno in alumnos:
        pdf.drawString(100, y, alumno.nombre)
        pdf.drawString(250, y, alumno.apellidos)
        pdf.drawString(400, y, str(alumno.fecha_nac))
        y -= 20

    fecha_generacion = datetime.date.today().strftime("%d-%m-%Y")
    pdf.drawString(30, 20, f"Fecha de generación: {fecha_generacion}")

    pdf.showPage()
    pdf.save()
    return response


def register(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegistroForm()
    return render(request, 'registration/register.html', {'form': form})


def logout_view(request):
    logout(request)
    return redirect('login')
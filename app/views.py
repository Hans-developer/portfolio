from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate 
from django.contrib.auth.decorators import login_required
from .models import *
from django.contrib import messages
from .forms import PerfilForm, ProjectoForm
from .models import Perfil, Projecto


from django.shortcuts import render
from .models import Perfil, Projecto

def index(request):
    # Obtenemos el primer perfil creado
    perfil = Perfil.objects.first() 
    # Traemos todos los proyectos
    proyectos = Projecto.objects.all()
    
    context = {
        'perfil': perfil,
        'proyectos': proyectos,
    }
    return render(request, 'home/index.html', context)



def login_v(request):
    if request.method == 'POST':
        u = request.POST['username']
        p = request.POST['password']
        user = authenticate(request, username=u, password=p)
        if user:
            login(request, user)
            return redirect('panel')
        else:
            return render(request, 'auth/login.html', {'error':'Usuario o contraseña incorrectos'})
    return render(request, 'auth/login.html')


@login_required
def panel(request):
    # Obtenemos el perfil o creamos uno vacío si no existe
    perfil, created = Perfil.objects.get_or_create(id=1) 
    proyectos = Projecto.objects.all()

    if request.method == 'POST' and 'actualizar_perfil' in request.POST:
        # Pasamos instance=perfil para que sobreescriba el mismo registro
        form_perfil = PerfilForm(request.POST, request.FILES, instance=perfil)
        if form_perfil.is_valid():
            form_perfil.save()
            messages.success(request, '¡Perfil actualizado correctamente!')
            return redirect('panel')
    else:
        form_perfil = PerfilForm(instance=perfil)

    return render(request, 'panel/panel.html', {
        'perfil': perfil,
        'proyectos': proyectos,
        'form_perfil': form_perfil,
    })

@login_required
def crear_proyecto(request):
    if request.method == 'POST':
        form = ProjectoForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, '¡Proyecto creado con éxito!')
            return redirect('panel')
    else:
        form = ProjectoForm()
    
    return render(request, 'panel/crear_proyecto.html', {'form': form})


@login_required
def editar_proyecto(request, id):
    proyecto = get_object_or_404(Projecto, id=id)
    if request.method == 'POST':
        form = ProjectoForm(request.POST, request.FILES, instance=proyecto)
        if form.is_valid():
            form.save()
            messages.success(request, "Proyecto actualizado.")
            return redirect('panel')
    else:
        form = ProjectoForm(instance=proyecto)
    
    return render(request, 'panel/editar_proyecto.html', {'form': form, 'proyecto': proyecto})


@login_required
def eliminar_proyecto(request, id):
    proyecto = get_object_or_404(Projecto, id=id)
    proyecto.delete()
    messages.success(request, 'Proyecto eliminado correctamente.')
    return redirect('panel')



def logout_v(request):
    logout(request)
    messages.info(request, "Has cerrado sesión correctamente.")
    return redirect('index')
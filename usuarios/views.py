from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render


# Registro de usuarios: crea la cuenta e inicia sesión automáticamente
def registro(request):
    if request.user.is_authenticated:
        return redirect('posts:inicio')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            usuario = form.save()
            login(request, usuario)
            return redirect('posts:inicio')
    else:
        form = UserCreationForm()
    return render(request, 'usuarios/registro.html', {'form': form})


# Perfil: solo accesible con sesión iniciada
@login_required
def perfil(request):
    return render(request, 'usuarios/perfil.html')
from django.shortcuts import render, get_object_or_404
from .models import Videojuego, Categoria

def home(request):
    videojuegos = Videojuego.objects.all()
    categorias = Categoria.objects.all()
    return render(request, 'home.html', {
        'videojuegos': videojuegos,
        'categorias': categorias
    })

def detalle_videojuego(request, id):
    juego = get_object_or_404(Videojuego, id=id)
    categorias = Categoria.objects.all()
    return render(request, 'detalle.html', {
        'juego': juego,
        'categorias': categorias
    })

def categoria_view(request, id):
    cat = get_object_or_404(Categoria, id=id)
    videojuegos = Videojuego.objects.filter(categoria=cat)
    categorias = Categoria.objects.all()
    return render(request, 'categoria.html', {
        'categoria': cat,
        'videojuegos': videojuegos,
        'categorias': categorias
    })
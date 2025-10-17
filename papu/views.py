from django.shortcuts import render, get_object_or_404
from .models import Producto

def principal(request):
    productos = Producto.objects.all()
    return render(request, "Principal.html", {'producto_list': productos})

def categorias(request, cat):
    productos = Producto.objects.filter(categoria=cat)
    return render(request, "Categorias.html", {'producto_list': productos, 'categoria': cat})

def detalles(request, id):
    producto = get_object_or_404(Producto, id=id)
    return render(request, "Detalles.html", {'producto': producto})

def biblioteca(request):
    productos = Producto.objects.all()
    return render(request, "Categorias.html", {'producto_list': productos, 'categoria': 'Todas'})

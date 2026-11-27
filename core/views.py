from django.shortcuts import render, get_object_or_404, redirect
from .models import Producto

def home(request):
    productos = Producto.objects.all()
    contexto = {
        'tienda_nombre': 'ElectronicsDH',
        'productos': productos,
    }
    return render(request, 'core/index.html', contexto)

def detalle_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    
    contexto = {
        'tienda_nombre': 'ElectronicsDH',
        'producto': producto,
    }
    return render(request, 'core/detalle.html', contexto)

def agregar_al_carrito(request, producto_id):
    carrito = request.session.get('carrito', {})
    producto = get_object_or_404(Producto, id=producto_id)
    
    # Si el producto ya está en el carrito, sumamos 1 a su cantidad; si no, lo creamos
    if str(producto_id) in carrito:
        carrito[str(producto_id)]['cantidad'] += 1
    else:
        carrito[str(producto_id)] = {
            'nombre': producto.nombre,
            'precio': float(producto.precio),
            'cantidad': 1,
        }   
    request.session['carrito'] = carrito
    return redirect('ver_carrito')
    
    # Guardamos los cambios de vuelta en la sesión de Django
    request.session['carrito'] = carrito
    return redirect('home') # O redirige a la página del carrito cuando la crees

def ver_carrito(request):
    carrito = request.session.get('carrito', {})
    total_general = sum(item['precio'] * item['cantidad'] for item in carrito.values())
    return render(request, 'core/carrito.html', {'carrito': carrito, 'total_general': total_general})

def eliminar_producto(request, producto_id):
    carrito = request.session.get('carrito', {})
    producto_id = str(producto_id)
    
    if producto_id in carrito:
        del carrito[producto_id]
        request.session['carrito'] = carrito
        
    return redirect('ver_carrito')

from django.shortcuts import redirect, get_object_or_404, render
from .models import Producto

def procesar_compra(request):
    carrito = request.session.get('carrito', {})
    
    if not carrito:
        return redirect('ver_carrito')
    
    # Recorremos cada producto del carrito para actualizar su stock en la base de datos
    for producto_id, item in carrito.items():
        producto = get_object_or_404(Producto, id=producto_id)
        
        # Descontamos la cantidad comprada del stock disponible
        producto.stock -= item['cantidad']
        producto.save()
        
    # Vaciamos el carrito de la sesión
    request.session['carrito'] = {}
    
    return render(request, 'core/compra_exitosa.html')    


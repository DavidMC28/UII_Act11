from django.shortcuts import render, get_object_or_404, redirect
from .models import Proveedor, Producto
from .forms import ProveedorForm, ProductoForm

def listar_proveedores(request):
    proveedores = Proveedor.objects.all()
    return render(request, 'listar_proveedores.html', {'proveedores': proveedores})

def detalle_proveedor(request, proveedor_id):
    proveedor = get_object_or_404(Proveedor, id=proveedor_id)
    productos_del_proveedor = proveedor.productos.all()
    return render(request, 'detalle_proveedor.html', {'proveedor': proveedor, 'productos_del_proveedor': productos_del_proveedor})

def crear_proveedor(request):
    if request.method == 'POST':
        form = ProveedorForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('app_proveedores:listar_proveedores')
    else:
        form = ProveedorForm()
    return render(request, 'formulario_proveedor.html', {'form': form, 'titulo': 'Crear Proveedor'})

def editar_proveedor(request, proveedor_id):
    proveedor = get_object_or_404(Proveedor, id=proveedor_id)
    if request.method == 'POST':
        form = ProveedorForm(request.POST, request.FILES, instance=proveedor)
        if form.is_valid():
            form.save()
            return redirect('app_proveedores:detalle_proveedor', proveedor_id=proveedor.id)
    else:
        form = ProveedorForm(instance=proveedor)
    return render(request, 'formulario_proveedor.html', {'form': form, 'titulo': 'Editar Proveedor'})

def borrar_proveedor(request, proveedor_id):
    proveedor = get_object_or_404(Proveedor, id=proveedor_id)
    if request.method == 'POST':
        proveedor.delete()
        return redirect('app_proveedores:listar_proveedores')
    return render(request, 'confirmar_borrar_proveedor.html', {'proveedor': proveedor})

def crear_producto(request, proveedor_id):
    proveedor = get_object_or_404(Proveedor, id=proveedor_id)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES)
        if form.is_valid():
            producto = form.save(commit=False)
            producto.proveedor = proveedor
            producto.save()
            return redirect('app_proveedores:detalle_proveedor', proveedor_id=proveedor.id)
    else:
        form = ProductoForm(initial={'proveedor': proveedor})
    return render(request, 'formulario_producto.html', {'form': form, 'titulo': f'Agregar Producto a {proveedor.empresa}', 'proveedor': proveedor})

def editar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    if request.method == 'POST':
        form = ProductoForm(request.POST, request.FILES, instance=producto)
        if form.is_valid():
            form.save()
            return redirect('app_proveedores:detalle_proveedor', proveedor_id=producto.proveedor.id)
    else:
        form = ProductoForm(instance=producto)
    return render(request, 'formulario_producto.html', {'form': form, 'titulo': f'Editar Producto: {producto.nombre}', 'proveedor': producto.proveedor})

def borrar_producto(request, producto_id):
    producto = get_object_or_404(Producto, id=producto_id)
    proveedor_id = producto.proveedor.id
    if request.method == 'POST':
        producto.delete()
        return redirect('app_proveedores:detalle_proveedor', proveedor_id=proveedor_id)
    return render(request, 'confirmar_borrar_producto.html', {'producto': producto, 'proveedor': producto.proveedor})
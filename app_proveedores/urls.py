from django.urls import path
from . import views

app_name = 'app_proveedores'

urlpatterns = [
    path('', views.listar_proveedores, name='listar_proveedores'),
    path('proveedor/<int:proveedor_id>/', views.detalle_proveedor, name='detalle_proveedor'),
    path('proveedor/crear/', views.crear_proveedor, name='crear_proveedor'),
    path('proveedor/editar/<int:proveedor_id>/', views.editar_proveedor, name='editar_proveedor'),
    path('proveedor/borrar/<int:proveedor_id>/', views.borrar_proveedor, name='borrar_proveedor'),  # ← AGREGAR ESTA
    path('proveedor/eliminar/<int:proveedor_id>/', views.borrar_proveedor, name='eliminar_proveedor'),  # ← Y ESTA
    path('proveedor/<int:proveedor_id>/producto/crear/', views.crear_producto, name='crear_producto'),
    path('producto/editar/<int:producto_id>/', views.editar_producto, name='editar_producto'),
    path('producto/borrar/<int:producto_id>/', views.borrar_producto, name='borrar_producto'),
]
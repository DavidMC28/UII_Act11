from django import forms
from .models import Proveedor, Producto

class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = ['empresa', 'contacto', 'telefono', 'email', 'direccion', 'categoria', 'foto']  # ← Agregar 'contacto'
        widgets = {
            'empresa': forms.TextInput(attrs={'class': 'form-control'}),
            'contacto': forms.TextInput(attrs={'class': 'form-control'}),  # ← Nuevo campo
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'direccion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'categoria': forms.TextInput(attrs={'class': 'form-control'}),
            'foto': forms.FileInput(attrs={'accept': 'image/*', 'class': 'form-control'}),
        }
        labels = {
            'empresa': 'Nombre de la Empresa',
            'contacto': 'Persona de Contacto',  # ← Nueva etiqueta
            'telefono': 'Teléfono',
            'email': 'Correo Electrónico',
            'direccion': 'Dirección',
            'categoria': 'Categoría',
            'foto': 'Logo/Foto',
        }

class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = ['nombre', 'categoria', 'precio', 'descripcion', 'existencias', 'foto', 'proveedor']
        widgets = {
            'nombre': forms.TextInput(attrs={'class': 'form-control'}),
            'categoria': forms.TextInput(attrs={'class': 'form-control'}),
            'precio': forms.NumberInput(attrs={'step': '0.01', 'min': '0', 'class': 'form-control'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'existencias': forms.NumberInput(attrs={'min': '0', 'class': 'form-control'}),
            'foto': forms.FileInput(attrs={'accept': 'image/*', 'class': 'form-control'}),
            'proveedor': forms.Select(attrs={'class': 'form-control'}),
        }
        labels = {
            'nombre': 'Nombre del Producto',
            'categoria': 'Categoría',
            'precio': 'Precio',
            'descripcion': 'Descripción',
            'existencias': 'Existencias',
            'foto': 'Imagen del Producto',
            'proveedor': 'Proveedor',
        }
from django.db import models

class Proveedor(models.Model):
    empresa = models.CharField(max_length=100)
    contacto = models.CharField(max_length=100, blank=True, null=True)  # ← NUEVO CAMPO
    telefono = models.CharField(max_length=20)
    email = models.EmailField()
    direccion = models.TextField()
    categoria = models.CharField(max_length=100)
    foto = models.ImageField(upload_to='proveedores/', blank=True, null=True)

    def __str__(self):
        return self.empresa

    class Meta:
        verbose_name = "Proveedor"
        verbose_name_plural = "Proveedores"
        ordering = ['empresa']

class Producto(models.Model):
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    descripcion = models.TextField(blank=True, null=True)
    existencias = models.IntegerField(default=0)
    foto = models.ImageField(upload_to='productos/', blank=True, null=True)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE, related_name='productos')

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ['nombre']
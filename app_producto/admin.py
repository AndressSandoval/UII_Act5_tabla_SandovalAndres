from django.contrib import admin

# Register your models here.
from .models import Producto
# registrar el modelo Producto en el admin
admin.site.register(Producto)
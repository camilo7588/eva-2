# Importamos el módulo admin de Django, que proporciona la interfaz de administración
from django.contrib import admin

# Importamos el modelo Tarea desde el archivo models.py del mismo directorio
from .models import Tarea

# Definimos una clase TareaAdmin que hereda de admin.ModelAdmin
# Esta clase personaliza cómo se muestra y administra el modelo Tarea en el panel de administración de Django
class TareaAdmin(admin.ModelAdmin):
    # list_display especifica los campos que se mostrarán en la lista de objetos en el admin
    # Aquí se muestran: título, prioridad, vigente, fecha de creación y fecha límite
    list_display = ('titulo', 'prioridad', 'vigente', 'fecha_creacion', 'fecha_limite')

    # list_filter permite filtrar los objetos por ciertos campos en el panel lateral
    # Se puede filtrar por: vigente, prioridad y fecha de creación
    list_filter = ('vigente', 'prioridad', 'fecha_creacion')

    # search_fields define los campos por los que se puede buscar en la barra de búsqueda
    # Se puede buscar por: título y descripción
    search_fields = ('titulo', 'descripcion')

# Registramos el modelo Tarea con la clase TareaAdmin en el sitio de administración
# Esto hace que el modelo aparezca en el panel de admin con las personalizaciones definidas
admin.site.register(Tarea, TareaAdmin)

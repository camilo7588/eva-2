# Importamos el módulo admin de Django para incluir las URLs del panel de administración
from django.contrib import admin
# Importamos las funciones path e include de django.urls para definir rutas URL
from django.urls import path, include

# Lista de patrones de URL para el proyecto
# Cada path define una ruta y qué vista o conjunto de URLs manejar
urlpatterns = [
    # Ruta para el panel de administración de Django, accesible en /admin/
    # admin.site.urls proporciona todas las URLs necesarias para el admin
    path('admin/', admin.site.urls),
    # Ruta raíz ('') que incluye todas las URLs definidas en tareas.urls
    # Esto significa que las URLs de la app 'tareas' estarán en la raíz del sitio
    path('', include('tareas.urls')),
]

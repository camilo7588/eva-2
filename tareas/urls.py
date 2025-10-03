# Importamos la función path para definir rutas URL
from django.urls import path
# Importamos las vistas desde el módulo views
from .views import TareaListView, TareaDetailView, TareaCreateView, TareaUpdateView, TareaDeleteView

# Lista de patrones de URL para la aplicación tareas
urlpatterns = [
    # Ruta para listar todas las tareas (página principal)
    path('', TareaListView.as_view(), name='tarea_list'),
    # Ruta para ver detalles de una tarea específica, donde <int:pk> es el ID de la tarea
    path('tarea/<int:pk>/', TareaDetailView.as_view(), name='tarea_detail'),
    # Ruta para crear una nueva tarea
    path('tarea/nueva/', TareaCreateView.as_view(), name='tarea_create'),
    # Ruta para editar una tarea existente, <int:pk> es el ID
    path('tarea/<int:pk>/editar/', TareaUpdateView.as_view(), name='tarea_update'),
    # Ruta para eliminar una tarea, <int:pk> es el ID
    path('tarea/<int:pk>/borrar/', TareaDeleteView.as_view(), name='tarea_delete'),
]

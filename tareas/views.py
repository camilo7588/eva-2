# Importamos reverse_lazy para redireccionar a URLs por nombre después de acciones
from django.urls import reverse_lazy
# Importamos vistas genéricas de Django para operaciones CRUD comunes
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
# Importamos el modelo Tarea para usarlo en las vistas
from .models import Tarea
# Importamos el formulario TareaForm para crear y editar tareas
from .forms import TareaForm

# Vista para listar todas las tareas
class TareaListView(ListView):
    model = Tarea  # Modelo a usar para la lista
    template_name = 'tareas/tarea_list.html'  # Plantilla a renderizar
    context_object_name = 'tareas'  # Nombre de la variable en el contexto de la plantilla

# Vista para mostrar detalles de una tarea específica
class TareaDetailView(DetailView):
    model = Tarea  # Modelo a usar
    template_name = 'tareas/tarea_detail.html'  # Plantilla para detalles
    context_object_name = 'tarea'  # Nombre de la variable en el contexto

# Vista para crear una nueva tarea
class TareaCreateView(CreateView):
    model = Tarea  # Modelo a crear
    form_class = TareaForm  # Formulario a usar
    template_name = 'tareas/tarea_form.html'  # Plantilla del formulario
    success_url = reverse_lazy('tarea_list')  # URL a redirigir tras éxito

# Vista para actualizar una tarea existente
class TareaUpdateView(UpdateView):
    model = Tarea  # Modelo a actualizar
    form_class = TareaForm  # Formulario a usar
    template_name = 'tareas/tarea_form.html'  # Plantilla del formulario
    success_url = reverse_lazy('tarea_list')  # URL a redirigir tras éxito

# Vista para eliminar una tarea
class TareaDeleteView(DeleteView):
    model = Tarea  # Modelo a eliminar
    template_name = 'tareas/tarea_confirm_delete.html'  # Plantilla de confirmación
    success_url = reverse_lazy('tarea_list')  # URL a redirigir tras éxito

# Importamos el módulo models de Django para definir modelos de base de datos
from django.db import models

# Definimos el modelo Tarea que representa una tarea en la base de datos
class Tarea(models.Model):
    # Campo para el título de la tarea, texto corto con máximo 120 caracteres
    titulo = models.CharField(max_length=120)
    # Campo para la descripción detallada de la tarea, texto largo sin límite
    descripcion = models.TextField()
    # Campo para la prioridad de la tarea, entero con valor por defecto 3
    prioridad = models.IntegerField(default=3)
    # Campo booleano para indicar si la tarea está vigente (activa), por defecto True
    vigente = models.BooleanField(default=True)
    # Campo de fecha y hora de creación, se establece automáticamente al crear
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    # Campo de fecha límite opcional, puede estar vacío
    fecha_limite = models.DateField(blank=True, null=True)

    # Método que devuelve una representación en cadena del objeto (usado en admin y shell)
    def __str__(self):
        return self.titulo

    # Clase Meta para opciones adicionales del modelo
    class Meta:
        # Ordena las tareas por fecha de creación en orden descendente (más recientes primero)
        ordering = ['-fecha_creacion']

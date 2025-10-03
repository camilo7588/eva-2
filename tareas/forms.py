# Importamos el módulo forms de Django para crear formularios
from django import forms
# Importamos el modelo Tarea para crear un formulario basado en él
from .models import Tarea
# Importamos date para manejar fechas
from datetime import date

# Definimos un formulario basado en el modelo Tarea
class TareaForm(forms.ModelForm):
    class Meta:
        # Modelo asociado al formulario
        model = Tarea
        # Campos que se mostrarán en el formulario
        fields = ['titulo', 'descripcion', 'prioridad', 'vigente', 'fecha_limite']
        # Widgets personalizados para los campos del formulario
        widgets = {
            # El campo fecha_limite usará un input de tipo fecha con restricción mínima a la fecha actual
            'fecha_limite': forms.DateInput(attrs={'type': 'date', 'min': date.today().isoformat()}),
        }

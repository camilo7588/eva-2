# Importamos Path de pathlib para manejar rutas de archivos de manera moderna y compatible con diferentes sistemas operativos
from pathlib import Path

# Definimos el directorio base del proyecto como el directorio padre del directorio actual
# Esto se usa para construir rutas absolutas a archivos como la base de datos
BASE_DIR = Path(__file__).resolve().parent.parent

# Clave secreta para la seguridad de Django (en producción, debe ser una cadena aleatoria segura)
SECRET_KEY = 'django-insecure-demo-key'

# Modo de depuración activado (True para desarrollo, False para producción)
DEBUG = True

# Lista de hosts permitidos para servir la aplicación (vacío permite localhost)
ALLOWED_HOSTS = []

# Lista de aplicaciones instaladas en el proyecto
# Incluye aplicaciones contribuidas por Django y nuestras aplicaciones personalizadas
INSTALLED_APPS = [
    'django.contrib.admin',  # Panel de administración de Django
    'django.contrib.auth',  # Sistema de autenticación de usuarios
    'django.contrib.contenttypes',  # Marco para tipos de contenido (usado internamente)
    'django.contrib.sessions',  # Gestión de sesiones de usuario
    'django.contrib.messages',  # Sistema de mensajes para usuarios
    'django.contrib.staticfiles',  # Gestión de archivos estáticos (CSS, JS, imágenes)
    'tareas',  # Nuestra aplicación personalizada para gestionar tareas
]

# Lista de middlewares que procesan las solicitudes HTTP antes y después de las vistas
# Los middlewares añaden funcionalidades como seguridad, sesiones, CSRF, etc.
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',  # Añade encabezados de seguridad
    'django.contrib.sessions.middleware.SessionMiddleware',  # Gestiona sesiones de usuario
    'django.middleware.common.CommonMiddleware',  # Maneja tareas comunes como reescritura de URLs
    'django.middleware.csrf.CsrfViewMiddleware',  # Protección contra ataques CSRF
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # Autenticación de usuarios
    'django.contrib.messages.middleware.MessageMiddleware',  # Mensajes para usuarios
    'django.middleware.clickjacking.XFrameOptionsMiddleware',  # Protección contra clickjacking
]

# Módulo que contiene la configuración de URLs raíz del proyecto
ROOT_URLCONF = 'evaluacion_tareas.urls'

# Configuración de motores de plantillas
TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',  # Motor de plantillas de Django
    'DIRS': [],  # Directorios adicionales para buscar plantillas (vacío usa por defecto)
    'APP_DIRS': True,  # Busca plantillas en directorios de aplicaciones
    'OPTIONS': {
        # Procesadores de contexto que añaden variables globales a las plantillas
        'context_processors': [
            'django.template.context_processors.debug',  # Variables de depuración
            'django.template.context_processors.request',  # Objeto request
            'django.contrib.auth.context_processors.auth',  # Usuario autenticado
            'django.contrib.messages.context_processors.messages',  # Mensajes del sistema
        ],
    },
}]

# Aplicación WSGI para servir la aplicación en producción
WSGI_APPLICATION = 'evaluacion_tareas.wsgi.application'

# Configuración de bases de datos
DATABASES = {
    'default': {  # Base de datos principal
        'ENGINE': 'django.db.backends.sqlite3',  # Motor de base de datos SQLite
        'NAME': BASE_DIR / 'db.sqlite3',  # Ruta al archivo de la base de datos
    }
}

# Código de idioma para internacionalización (es-es para español de España)
LANGUAGE_CODE = 'es-es'

# Zona horaria del proyecto
TIME_ZONE = 'UTC'

# Habilitar internacionalización (traducciones)
USE_I18N = True

# Habilitar zonas horarias
USE_TZ = True

# URL base para archivos estáticos
STATIC_URL = 'static/'

# Campo automático por defecto para claves primarias
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

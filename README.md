# Plataforma de Vinculación Universitaria

Prototipo web para conectar estudiantes con empresas mediante portafolios de proyectos y retos profesionales, como respuesta al **ODS 8: Trabajo decente y crecimiento económico**.

## Requisitos

- Python 3.10 o posterior
- pip

El proyecto usa Django 5.2, SQLite y archivos locales para el desarrollo.

## Instalación y ejecución en Windows

Desde PowerShell, en la raíz del repositorio:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py runserver
```

Si PowerShell impide activar el entorno virtual, permite la activación solo en la sesión actual y vuelve a intentarlo:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
.\.venv\Scripts\Activate.ps1
```

Abre <http://127.0.0.1:8000/> en el navegador. Para detener el servidor, presiona `Ctrl+C` en la terminal.

## Instalación y ejecución en macOS o Linux

Desde la raíz del repositorio:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
python manage.py runserver
```

Abre <http://127.0.0.1:8000/> en el navegador. Para detener el servidor, presiona `Ctrl+C` en la terminal.

## Configuración

La aplicación carga las variables del archivo `.env`. `.env.example` incluye valores para desarrollo:

- `DJANGO_SECRET_KEY`: clave de Django; reemplázala por una clave propia fuera del entorno local.
- `DJANGO_DEBUG`: activa o desactiva el modo de depuración.
- `DJANGO_ALLOWED_HOSTS`: hosts permitidos, separados por comas.
- `PLATFORM_NAME`: nombre mostrado por la plataforma.

Los correos de verificación se imprimen en la consola durante el desarrollo. La base de datos SQLite se crea en `db.sqlite3` al ejecutar las migraciones.

## Comandos útiles

Con el entorno virtual activado:

```bash
python manage.py createsuperuser  # Crear una cuenta para el sitio de administración
python manage.py test             # Ejecutar las pruebas
```

El panel administrativo está disponible en <http://127.0.0.1:8000/admin/>.

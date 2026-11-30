# Blog Django

Blog web desarrollado con Django. Permite publicar, editar y eliminar posts con imágenes, y tiene registro e inicio de sesión de usuarios. Es el proyecto integrador del curso.

## Tecnologías

- Python
- Django
- SQLite
- Pillow (manejo de imágenes)
- HTML y CSS

## Funcionalidades principales

- Listado de posts y página de detalle de cada post.
- Crear, editar y eliminar posts desde la interfaz web (el borrado pide confirmación).
- Imagen opcional por post; si un post no tiene imagen, las páginas se ven igual.
- Registro de usuarios, inicio de sesión y cierre de sesión.
- Página de perfil del usuario.
- Rutas protegidas: crear, editar, eliminar posts y ver el perfil requieren sesión iniciada. Los visitantes anónimos pueden ver el listado y el detalle de los posts.
- Panel de administración de Django en `/admin/`.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/Tobias-Cavodeassi/blog_django.git
cd blog_django
```

Crear el entorno virtual:

```bash
python -m venv venv
```

Activar el entorno virtual:

En Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

En Windows con Git Bash:

```bash
source venv/Scripts/activate
```

En Linux o macOS:

```bash
source venv/bin/activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

Crear la base de datos (migraciones):

```bash
python manage.py migrate
```

Iniciar el servidor de desarrollo:

```bash
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000/

## Cómo probar el proyecto desde cero

El repositorio no incluye `db.sqlite3` ni la carpeta `media/` (son archivos locales). Se generan solos al ejecutar el proyecto:

1. Ejecutar `python manage.py migrate` para crear la base de datos.
2. Registrarse en http://127.0.0.1:8000/usuarios/registro/ (o iniciar sesión si ya hay cuenta).
3. Entrar a "Crear post", completar el formulario y subir una imagen. La carpeta `media/posts/` se crea automáticamente.
4. Probar editar y eliminar el post, y cerrar sesión.
5. Cerrar sesión y comprobar que http://127.0.0.1:8000/posts/crear/ redirige al login.

## Panel de administración

Para acceder a `/admin/` hay que crear un superusuario:

```bash
python manage.py createsuperuser
```

## Estructura del proyecto

- `blog_project/`: configuración del proyecto (`settings.py`, `urls.py`).
- `posts/`: app de los posts (modelo, formulario, vistas CRUD, templates y estilos).
- `usuarios/`: app de usuarios (registro, login, logout y perfil).

## Autor

Tobías Cavodeassi - https://github.com/Tobias-Cavodeassi
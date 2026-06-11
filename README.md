# qsl-card-generator

Aplicacion web MVP en Flask para generar tarjetas QSL de radioaficionado.

Permite cargar los datos de un QSO desde un formulario y renderizar una vista
previa imprimible de una tarjeta QSL.

## Estructura

```text
qsl-card-generator/
  .gitignore
  app.py
  requirements.txt
  README.md
  templates/
    base.html
    index.html
    preview.html
  static/
    css/
      styles.css
    img/
      qsl-header.png
  output/  # generado localmente, ignorado por Git
```

## Ejecucion local

Desde la carpeta del proyecto:

```bash
cd qsl-card-generator
python -m venv .venv
```

En Windows:

```bat
.venv\Scripts\activate
python -m pip install -r requirements.txt
python app.py
```

En Linux/macOS:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Abrir en el navegador:

```text
http://127.0.0.1:5000
```

El proyecto usa la estructura estandar de Flask: templates en `templates/` y
archivos estaticos en `static/`.

## Deploy en PythonAnywhere

1. Crear una cuenta en PythonAnywhere desde el sitio oficial.
2. Subir el proyecto a PythonAnywhere o clonarlo desde GitHub:

```bash
git clone https://github.com/tu_usuario/qsl-card-generator.git
```

3. Crear un virtualenv dentro de PythonAnywhere:

```bash
cd qsl-card-generator
python3 -m venv .venv
source .venv/bin/activate
```

4. Instalar dependencias:

```bash
pip install -r requirements.txt
```

5. Crear una nueva Web App tipo Flask desde la pestania Web.
6. Configurar el archivo WSGI para apuntar a `app.py`. En el archivo WSGI de PythonAnywhere, usar una configuracion como esta:

```python
import sys

project_home = "/home/tu_usuario/qsl-card-generator"
if project_home not in sys.path:
    sys.path.insert(0, project_home)

from app import app as application
```

7. Configurar la ruta del proyecto en la Web App:

```text
Source code: /home/tu_usuario/qsl-card-generator
Working directory: /home/tu_usuario/qsl-card-generator
```

Tambien configurar la ruta de archivos estaticos:

```text
URL: /static/
Directory: /home/tu_usuario/qsl-card-generator/static/
```

8. Recargar la Web App desde el boton Reload.
9. Probar la URL publica asignada por PythonAnywhere.

La aplicacion expone la variable `app` en `app.py`, compatible con WSGI:

```python
from app import app as application
```

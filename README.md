PRUEBA TÉCNICA – CRUD ESTUDIANTES (FLASK + DJANGO)

Proyecto desarrollado como parte de una prueba técnica para Desarrollador(a) Python.
Incluye un backend en Flask + SQLAlchemy + Marshmallow (con MySQL/SQLite) y un frontend en Django
que consume la API vía requests. Se incluyen colección de Postman y variables de entorno de ejemplo
para reproducir el entorno fácilmente.

------------------------------------------------------------
ESTRUCTURA DEL PROYECTO
------------------------------------------------------------
estudiantes-app/
├─ api_flask/                     # API REST (Flask)
│  ├─ app.py
│  ├─ db.py
│  ├─ models.py
│  ├─ schemas.py
│  ├─ requirements.txt
│  └─ .env.example                # Variables ejemplo (no contiene secretos)
│
├─ ui_django/                     # UI (Django) que consume la API
│  ├─ manage.py
│  ├─ alumnos/
│  │  ├─ views.py
│  │  └─ templates/alumnos/
│  │     ├─ lista.html
│  │     ├─ crear.html
│  │     └─ editar.html
│  ├─ requirements.txt
│  └─ .env.example
│
├─ postman/
│  ├─ Estudiantes_API.postman_collection.json
│  └─ Local_Flask.postman_environment.json
│
├─ db_dump/
│  └─ estudiantes_db.sql          # (opcional) Dump SQL para pruebas
│
└─ README.txt

------------------------------------------------------------
CONFIGURACIÓN Y EJECUCIÓN
------------------------------------------------------------

1) BACKEND – FLASK
------------------------------------------------------------
cd api_flask
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Variables de entorno (crear desde el ejemplo)
copy .env.example .env
# Editar .env con tus credenciales si usas MySQL; por defecto puedes usar SQLite

python app.py
# Running on http://127.0.0.1:5000

Variables sugeridas (api_flask/.env.example):
DB_HOST=127.0.0.1
DB_PORT=3306
DB_USER=flask_user
DB_PASSWORD=changeme
DB_NAME=estudiantes_db
PORT=5000
ALLOWED_ORIGINS=http://127.0.0.1:8000,http://localhost:8000

------------------------------------------------------------
2) FRONTEND – DJANGO
------------------------------------------------------------
cd ui_django
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Variables de entorno de la UI
copy .env.example .env
# Asegúrate que apunte al backend Flask:
# API_URL=http://127.0.0.1:5000

python manage.py migrate
python manage.py runserver 8000
# UI en http://127.0.0.1:8000

Variables sugeridas (ui_django/.env.example):
API_URL=http://127.0.0.1:5000

------------------------------------------------------------
3) PRUEBAS CON POSTMAN
------------------------------------------------------------
En la carpeta /postman se incluye:
- Estudiantes_API.postman_collection.json
- Local_Flask.postman_environment.json (con base_url=http://127.0.0.1:5000)

CÓMO USAR:
1. Abrir Postman → Import → subir ambos archivos.
2. Seleccionar el environment Local Flask.
3. Ejecutar endpoints en orden:
   - GET /estudiantes (lista)
   - POST /estudiantes (crea)
   - GET /estudiantes/{id} (consulta)
   - PUT /estudiantes/{id} (actualiza)
   - DELETE /estudiantes/{id} (elimina)

Ejemplo JSON (POST/PUT):
{
  "nombre": "Juan Pérez",
  "edad": 23,
  "correo": "juan.perez@example.com"
}

------------------------------------------------------------
CHECKLIST FINAL
------------------------------------------------------------
[✔] API REST Flask con CRUD de estudiantes
[✔] Persistencia en BD (MySQL/SQLite)
[✔] UI Django consumiendo la API
[✔] Colección de Postman y environment exportados
[✔] Archivos .env.example sin secretos
[✔] requirements.txt en backend y frontend
[✔] README con pasos claros de ejecución

------------------------------------------------------------
TECNOLOGÍAS
------------------------------------------------------------
Backend: Flask, Flask-CORS, SQLAlchemy, Marshmallow
Frontend: Django, Requests
BD: MySQL / SQLite
Pruebas: Postman

------------------------------------------------------------
AUTORA
------------------------------------------------------------
Zaira Edith Macías Marín
Correo: zairaedithmaciasmarin@gmail.com
Fecha: Octubre 2025

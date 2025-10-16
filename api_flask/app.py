import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from sqlalchemy.exc import IntegrityError

from db import init_db, db
from models import Estudiante
from schemas import estudiante_schema, estudiantes_schema

app = Flask(__name__)

# CORS: permite solo tu UI local (127.0.0.1 y localhost en puerto 8000)
CORS(app, resources={
    r"/estudiantes*": {
        "origins": [
            "http://127.0.0.1:8000",
            "http://localhost:8000"
        ]
    }
})

# Inicializa SQLAlchemy
init_db(app)

# ---------- Rutas ----------
@app.get("/estudiantes")
def listar():
    datos = Estudiante.query.order_by(Estudiante.id.desc()).all()
    return jsonify(estudiantes_schema.dump(datos)), 200


@app.get("/estudiantes/<int:eid>")
def obtener(eid):
    est = Estudiante.query.get_or_404(eid)
    return jsonify(estudiante_schema.dump(est)), 200


@app.post("/estudiantes")
def crear():
    d = request.get_json() or {}

    # Validaciones mínimas
    for campo in ("nombre", "edad", "correo"):
        if campo not in d:
            return jsonify({"error": f"falta campo '{campo}'"}), 400
    try:
        edad = int(d["edad"])
    except (TypeError, ValueError):
        return jsonify({"error": "edad debe ser número entero"}), 400
    if edad <= 0:
        return jsonify({"error": "edad debe ser > 0"}), 400
    correo = str(d["correo"]).strip().lower()
    if "@" not in correo or "." not in correo:
        return jsonify({"error": "correo inválido"}), 400

    nuevo = Estudiante(
        nombre=str(d["nombre"]).strip(),
        edad=edad,
        correo=correo
    )
    db.session.add(nuevo)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        # Probable violación de UNIQUE (correo)
        return jsonify({"error": "correo ya existe", "campo": "correo"}), 409

    return jsonify(estudiante_schema.dump(nuevo)), 201


@app.put("/estudiantes/<int:eid>")
def actualizar(eid):
    est = Estudiante.query.get_or_404(eid)
    d = request.get_json() or {}

    if "nombre" in d:
        est.nombre = str(d["nombre"]).strip()

    if "edad" in d:
        try:
            nueva_edad = int(d["edad"])
        except (TypeError, ValueError):
            return jsonify({"error": "edad debe ser número entero"}), 400
        if nueva_edad <= 0:
            return jsonify({"error": "edad debe ser > 0"}), 400
        est.edad = nueva_edad

    if "correo" in d:
        nuevo_correo = str(d["correo"]).strip().lower()
        if "@" not in nuevo_correo or "." not in nuevo_correo:
            return jsonify({"error": "correo inválido"}), 400
        est.correo = nuevo_correo

    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({"error": "correo ya existe", "campo": "correo"}), 409

    return jsonify(estudiante_schema.dump(est)), 200


@app.delete("/estudiantes/<int:eid>")
def borrar(eid):
    est = Estudiante.query.get_or_404(eid)
    db.session.delete(est)
    db.session.commit()
    return jsonify({"ok": True}), 200


# Manejadores de error (mejor DX/UX) 
@app.errorhandler(404)
def not_found(err):
    return jsonify({"error": "no encontrado"}), 404

@app.errorhandler(400)
def bad_request(err):
    return jsonify({"error": "solicitud inválida"}), 400


if __name__ == "__main__":
    # Crea tablas en dev si no existen
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=int(os.getenv("PORT", 5000)))
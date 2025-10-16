from flask_marshmallow import Marshmallow
from models import Estudiante

ma = Marshmallow()

class EstudianteSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = Estudiante
        load_instance = True

estudiante_schema = EstudianteSchema()
estudiantes_schema = EstudianteSchema(many=True)
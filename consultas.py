from models import db, Persona, Pasaporte, Mascota, Curso
from sqlalchemy import select

# CRUD (CREATE, READ, UPDATE, DELETE) => SELECT, INSERT, UPDATE, DELETE

# SELECT
# SELECT * FROM persona
# SELECT * FROM persona WHERE id = 1

# Metodo Tradicional
personas = Persona.query.all() # SELECT * FROM personas

persona = Persona.query.get(1) # SELECT * FROM persona WHERE id = 1

persona = Persona.query.filter_by(nombre="Luis") # SELECT * FROM personas WHERE nombre='Luis'

# Metodo Moderno

# Todas las personas
personas = db.session.execute(select(Persona)).scalars().all() # SELECT * FROM personas # [] / [<Persona 1>]

# Obtener una persona por id
persona = db.session.execute(select(Persona).where(Persona.id==1)).scalar_one_or_none() # <Persona 1> / None

# Obtener una persona por el nombre
personas = db.session.execute(select(Persona).where(Persona.nombre == 'Luis')).scalars().all()


# INSERT
# INSERT INTO personas (nombre, fecha_nac) VALUES ('Luis', '1981-12-12')

persona = Persona()
persona.nombre = 'Luis'
persona.fecha_nac = '1981-12-12'

db.session.add(persona) # INSERT INTO personas (nombre, fecha_nac) VALUES ('Luis', '1981-12-12')
db.session.commit()

# UPDATE
# UPDATE personas SET nombre='Luis Javier' WHERE id = 1

# MT
persona = Persona.query.get(1)
persona.nombre = 'Luis Javier'
db.session.commit()

# MM
persona = db.session.get(Persona, 1)
persona.nombre = 'Luis Javier'
db.session.commit()

# DELETE
persona = Persona.query.get(1)
db.session.delete(persona)
db.session.commit()

persona = db.session.get(Persona, 1)
db.session.delete(persona)
db.session.commit()


curso = Curso(
    nombre="Aleman"
)
db.session.add(curso)
db.session.commit()
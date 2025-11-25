# flask-sqlalchemy
from flask_sqlalchemy import SQLAlchemy

# sqlalchemy
from typing import List
from sqlalchemy import Integer, String, Boolean, DateTime, ForeignKey, Column, Table
from sqlalchemy.orm import declarative_base, Mapped, mapped_column, relationship, backref

Base = declarative_base() # sqlalchemy  
db = SQLAlchemy() # flask-sqlalchemy

# table estudiantes_cursos
estudiantes_curso = Table(
    'estudiantes_cursos',
    Column('persona_id', Integer, ForeignKey('personas.id')),
    Column('curso_id', Integer, ForeignKey('cursos.id'))                      
)

# metodo tradicional
class Persona(Base):
    __tablename__ = 'personas'
    
    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False)
    fecha_nac = Column(DateTime)
    
    pasaporte = relationship("Pasaporte", back_populates="persona", uselist=False)
    mascotas = relationship("Mascota", back_populates="persona")
    
    cursos = relationship("Curso", secondary=estudiantes_curso, backref=backref('cursos', lazy='dynamic'))

# Metodo Moderno
class Persona(Base):
    __tablename__ = 'personas'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False)
    fecha_nac: Mapped[str] = mapped_column(DateTime)
    pasaporte: Mapped["Pasaporte"] = relationship(back_populates="persona")
    mascotas: Mapped[List["Mascota"]] = relationship(back_populates="persona")
    cursos: Mapped[List["Curso"]] = relationship(secondary=estudiantes_curso, back_populates="personas")
    
    
# Metodo Tradicional
class Pasaporte(Base):
    __tablename__ = 'pasaportes'
    
    id = Column(Integer, primery_key=True)
    numero = Column(String(20), nullable=False, unique=True)
    persona_id = Column(Integer, ForeignKey('personas.id'), nullable=False)
   
    persona = relationship("Persona", back_populates="pasaporte")
    
# Metodo Moderno
class Pasaporte(Base):
    __tablename__ = 'pasaportes'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    numero: Mapped[str] = mapped_column(String(20), nullable=False)
    persona_id: Mapped[int] = mapped_column(ForeignKey('personas.id'))
    
    persona: Mapped["Persona"] = relationship(back_populates="pasaporte") 

# Metodo Tradicional
class Mascota(Base):
    __tablename__ = 'mascotas'
    
    id = Column(Integer, primary_key=True)
    nombre = Column(String(20), nullable=False)
    tipo = Column(String(20), nullable=False)
    persona_id = Column(Integer, ForeignKey('personas.id'), nullable=False)
    persona = relationship("Persona", back_populates="mascotas")

# Metodo Moderno
class Mascota(Base):
    pass


# Metodo Tradicional
class Curso(Base):
    __tablename__ = 'cursos'
    
    id = Column(Integer, primary_key=True)
    nombre = Column(String(100), nullable=False, unique=True)

# Metodo Moderno
class Curso(Base):
    __tablename__ = 'cursos'
    
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    personas = Mapped[List["Persona"]] = relationship(secondary=estudiantes_curso, back_populates="cursos")
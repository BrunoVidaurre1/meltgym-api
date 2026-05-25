from sqlalchemy import Column, Integer, String, DateTime, DECIMAL, ForeignKey, Text
from app.database import Base

class Usuario(Base):
    __tablename__ = "usuarios"

    id_usuario = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    apellido = Column(String(100))
    correo = Column(String(100), unique=True)
    contraseña = Column(String(255))
    telefono = Column(String(20))


class Membresia(Base):
    __tablename__ = "membresias"

    id_membresia = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(50))
    duracion_meses = Column(Integer)
    precio = Column(DECIMAL(10,2))


class Clase(Base):
    __tablename__ = "clases"

    id_clase = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100))
    descripcion = Column(Text)
    cupo_maximo = Column(Integer)
    horario = Column(String(100))
    instructor = Column(String(100))
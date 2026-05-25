from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from fastapi.middleware.cors import CORSMiddleware

from app.database import SessionLocal
from app.models import Usuario, Membresia, Clase
from app.schemas import UsuarioCreate

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# =========================================================
# CONEXIÓN DB
# =========================================================

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# =========================================================
# ROOT
# =========================================================

@app.get("/")
def root():
    return {"mensaje": "API gimnasio funcionando"}


# =========================================================
# USUARIOS
# =========================================================

@app.post("/usuarios")
def crear_usuario(
    usuario: UsuarioCreate,
    db: Session = Depends(get_db)
):

    nuevo_usuario = Usuario(
        nombre=usuario.nombre,
        apellido=usuario.apellido,
        correo=usuario.correo,
        contraseña=usuario.contraseña,
        telefono=usuario.telefono
    )

    db.add(nuevo_usuario)
    db.commit()

    return {"mensaje": "Usuario creado"}


@app.get("/usuarios")
def obtener_usuarios(
    db: Session = Depends(get_db)
):

    usuarios = db.query(Usuario).all()

    return usuarios


@app.get("/usuarios/{id_usuario}")
def obtener_usuario(
    id_usuario: int,
    db: Session = Depends(get_db)
):

    usuario = db.query(Usuario).filter(
        Usuario.id_usuario == id_usuario
    ).first()

    return usuario


@app.put("/usuarios/{id_usuario}")
def actualizar_usuario(
    id_usuario: int,
    usuario_actualizado: UsuarioCreate,
    db: Session = Depends(get_db)
):

    usuario = db.query(Usuario).filter(
        Usuario.id_usuario == id_usuario
    ).first()

    usuario.nombre = usuario_actualizado.nombre
    usuario.apellido = usuario_actualizado.apellido
    usuario.correo = usuario_actualizado.correo
    usuario.contraseña = usuario_actualizado.contraseña
    usuario.telefono = usuario_actualizado.telefono

    db.commit()

    return {"mensaje": "Usuario actualizado"}


@app.delete("/usuarios/{id_usuario}")
def eliminar_usuario(
    id_usuario: int,
    db: Session = Depends(get_db)
):

    usuario = db.query(Usuario).filter(
        Usuario.id_usuario == id_usuario
    ).first()

    db.delete(usuario)
    db.commit()

    return {"mensaje": "Usuario eliminado"}


# =========================================================
# MEMBRESÍAS
# =========================================================

@app.get("/membresias")
def obtener_membresias(
    db: Session = Depends(get_db)
):

    membresias = db.query(Membresia).all()

    return membresias


@app.post("/membresias")
def crear_membresia(
    nombre: str,
    duracion_meses: int,
    precio: float,
    db: Session = Depends(get_db)
):

    nueva_membresia = Membresia(
        nombre=nombre,
        duracion_meses=duracion_meses,
        precio=precio
    )

    db.add(nueva_membresia)
    db.commit()

    return {"mensaje": "Membresía creada"}


# =========================================================
# CLASES
# =========================================================

@app.get("/clases")
def obtener_clases(
    db: Session = Depends(get_db)
):

    clases = db.query(Clase).all()

    return clases


@app.get("/clases/{id_clase}")
def obtener_clase(
    id_clase: int,
    db: Session = Depends(get_db)
):

    clase = db.query(Clase).filter(
        Clase.id_clase == id_clase
    ).first()

    return clase


@app.post("/clases")
def crear_clase(
    nombre: str,
    descripcion: str,
    cupo_maximo: int,
    horario: str,
    instructor: str,
    db: Session = Depends(get_db)
):

    nueva_clase = Clase(
        nombre=nombre,
        descripcion=descripcion,
        cupo_maximo=cupo_maximo,
        horario=horario,
        instructor=instructor
    )

    db.add(nueva_clase)
    db.commit()

    return {"mensaje": "Clase creada"}


@app.put("/clases/{id_clase}")
def actualizar_clase(
    id_clase: int,
    nombre: str,
    descripcion: str,
    cupo_maximo: int,
    horario: str,
    instructor: str,
    db: Session = Depends(get_db)
):

    clase = db.query(Clase).filter(
        Clase.id_clase == id_clase
    ).first()

    clase.nombre = nombre
    clase.descripcion = descripcion
    clase.cupo_maximo = cupo_maximo
    clase.horario = horario
    clase.instructor = instructor

    db.commit()

    return {"mensaje": "Clase actualizada"}


@app.delete("/clases/{id_clase}")
def eliminar_clase(
    id_clase: int,
    db: Session = Depends(get_db)
):

    clase = db.query(Clase).filter(
        Clase.id_clase == id_clase
    ).first()

    db.delete(clase)
    db.commit()

    return {"mensaje": "Clase eliminada"}


# =========================================================
# INSCRIPCIONES
# =========================================================

@app.post("/inscripciones")
def inscribir_usuario(
    id_usuario: int,
    id_clase: int,
    db: Session = Depends(get_db)
):

    db.execute(
        f"""
        INSERT INTO inscripciones_clases
        (id_usuario, id_clase)
        VALUES
        ({id_usuario}, {id_clase})
        """
    )

    db.commit()

    return {"mensaje": "Usuario inscrito a clase"}


@app.get("/inscripciones")
def obtener_inscripciones(
    db: Session = Depends(get_db)
):

    resultado = db.execute(
        """
        SELECT
            ic.id_inscripcion,
            u.nombre,
            c.nombre AS clase
        FROM inscripciones_clases ic
        JOIN usuarios u
            ON ic.id_usuario = u.id_usuario
        JOIN clases c
            ON ic.id_clase = c.id_clase
        """
    )

    return resultado.fetchall()


# =========================================================
# PAGOS
# =========================================================

@app.post("/pagos")
def registrar_pago(
    id_usuario: int,
    id_membresia: int,
    monto: float,
    fecha_inicio: str,
    fecha_fin: str,
    metodo_pago: str,
    db: Session = Depends(get_db)
):

    db.execute(
        f"""
        INSERT INTO pagos
        (
            id_usuario,
            id_membresia,
            monto,
            fecha_inicio,
            fecha_fin,
            metodo_pago
        )
        VALUES
        (
            {id_usuario},
            {id_membresia},
            {monto},
            '{fecha_inicio}',
            '{fecha_fin}',
            '{metodo_pago}'
        )
        """
    )

    db.commit()

    return {"mensaje": "Pago registrado"}


@app.get("/pagos")
def obtener_pagos(
    db: Session = Depends(get_db)
):

    pagos = db.execute(
        """
        SELECT
            p.id_pago,
            u.nombre,
            m.nombre AS membresia,
            p.monto,
            p.fecha_pago
        FROM pagos p
        JOIN usuarios u
            ON p.id_usuario = u.id_usuario
        JOIN membresias m
            ON p.id_membresia = m.id_membresia
        """
    )

    return pagos.fetchall()
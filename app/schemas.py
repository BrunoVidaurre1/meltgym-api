from pydantic import BaseModel

class UsuarioCreate(BaseModel):
    nombre: str
    apellido: str
    correo: str
    contraseña: str
    telefono: str


class UsuarioResponse(BaseModel):
    id_usuario: int
    nombre: str
    apellido: str
    correo: str

    class Config:
        from_attributes = True
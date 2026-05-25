# Guía para levantar el backend del gimnasio en Windows 11

Esta guía explica cómo:

1. Importar la base de datos usando el archivo `.sql`
2. Configurar el backend de FastAPI
3. Ejecutar Swagger
4. Conectar el frontend en React

# 1. Crear la base de datos

Abrir:

* MySQL Workbench
* o MySQL Command Line

Crear una base vacía:

CREATE DATABASE gimnasio;

---

# 2. Importar el archivo `.sql`

En MySQL Workbench:

### Server → Data Import

Seleccionar:

Import from Self-Contained File

Elegir el archivo:

gimnasio.sql

Seleccionar la base:

gimnasio

Presionar:

Start Import

---

# 3. Verificar tablas

Ejecutar:

USE gimnasio;

SHOW TABLES;

Debe mostrar:

usuarios
membresias
pagos
clases
inscripciones_clases

---

# 4. Extraer el backend ZIP

Extraer el proyecto:

gym_backend.zip

---

# 5. Abrir el backend en VSCode

Instalar:

[Visual Studio Code](https://code.visualstudio.com/?utm_source=chatgpt.com)

Abrir la carpeta:

gym_backend

---

# 6. Crear entorno virtual

Abrir terminal en VSCode:

python -m venv venv

---

# 7. Activar entorno virtual

En Windows:

venv\Scripts\activate

Si aparece:

(venv)

ya está activado.

---

# 8. Instalar dependencias

pip install fastapi uvicorn sqlalchemy pymysql python-dotenv

---

# 9. Configurar archivo `.env`

Poner nombre de usuario y contraseña de la conexión creada en MySqlworkbench

Contenido:

DATABASE_URL=mysql+pymysql://USUARIO:PASSWORD@localhost/meltgym

Ejemplo:

DATABASE_URL=mysql+pymysql://root:123456@localhost/meltgym

---

# 10. Ejecutar el backend

Desde la raíz del proyecto:

uvicorn app.main:app --reload

Si todo funciona aparecerá:

Uvicorn running on http://127.0.0.1:8000

---

# 11. Probar Swagger

Abrir en navegador:

http://127.0.0.1:8000/docs

Swagger permite:

* probar endpoints
* enviar datos
* verificar respuestas
* probar CRUD completo

---

# 12. Probar endpoint

Ejemplo:

## POST `/usuarios`

Request Body:

{
  "nombre": "Cesar",
  "apellido": "Gutierrez",
  "correo": "cesar@gmail.com",
  "contraseña": "123456",
  "telefono": "6561234567"
}

Presionar:

Execute

---

# 13. Verificar en MySQL

Ejecutar:

SELECT * FROM usuarios;

---

# 14. Conectar React al backend

En React usar:

fetch("http://127.0.0.1:8000/usuarios")
  .then(res => res.json())
  .then(data => console.log(data))

---

# 15. Endpoints disponibles

## Usuarios

| Método | Endpoint       |
| ------ | -------------- |
| GET    | /usuarios      |
| GET    | /usuarios/{id} |
| POST   | /usuarios      |
| PUT    | /usuarios/{id} |
| DELETE | /usuarios/{id} |

---

## Clases

| Método | Endpoint     |
| ------ | ------------ |
| GET    | /clases      |
| GET    | /clases/{id} |
| POST   | /clases      |
| PUT    | /clases/{id} |
| DELETE | /clases/{id} |

---

## Membresías

| Método | Endpoint    |
| ------ | ----------- |
| GET    | /membresias |
| POST   | /membresias |

---

## Pagos

| Método | Endpoint |
| ------ | -------- |
| GET    | /pagos   |
| POST   | /pagos   |

---

## Inscripciones

| Método | Endpoint       |
| ------ | -------------- |
| GET    | /inscripciones |
| POST   | /inscripciones |

---

# 16. Si aparece error de dependencias

Ejecutar:

pip install -r requirements.txt

Si no existe `requirements.txt`, crearlo:

pip freeze > requirements.txt


# 17. Cómo apagar el backend

En la terminal:

CTRL + C

---

# 16. Cómo volver a iniciarlo después

en la terminal:

venv\Scripts\activate

uvicorn app.main:app --reload
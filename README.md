# AutoServicio

Sistema web para la gestión de automóviles, propietarios, mecánicos y arreglos en un taller de autos.

---

## Requisitos

- Python 3.8 o superior
- MySQL Server (8.x recomendado)
- pip (gestor de paquetes de Python)

---

## Instalación

### 1. Clona el repositorio

```sh
git clone https://github.com/tuusuario/AutoServicio.git
cd AutoServicio
```

### 2. Instala las dependencias de Python

```sh
pip install -r requirements.txt
```

### 3. Crea la base de datos

1. Abre MySQL Workbench o una terminal de MySQL.
2. Ejecuta el script SQL incluido para crear la base de datos y las tablas, e insertar los datos de ejemplo:

   **Desde la terminal:**
   ```sh
   mysql -u TU_USUARIO -p < database/autoservicio.sql
   ```
   Cambia `TU_USUARIO` por tu usuario de MySQL.

   **O desde MySQL Workbench:**
   - Abre el archivo `database/autoservicio.sql`.
   - Selecciona todo el contenido y ejecútalo.

### 4. Configura la conexión a la base de datos

Abre el archivo `app.py` y verifica que los datos de conexión coincidan con tu configuración de MySQL:

```python
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="TU_CONTRASEÑA",
    database="autoservicio"
)
```
Cambia `user` y `password` según corresponda.

---

## Ejecución

En la raíz del proyecto, ejecuta:

```sh
python app.py
```

La aplicación estará disponible en [http://localhost:5000](http://localhost:5000).

---

## Estructura del proyecto

```
AutoServicio/
│
├── app.py
├── requirements.txt
├── database/
│   └── autoservicio.sql
├── Estilos/
│   └── estilosindex.css
├── templates/
│   └── index.html
└── README.md
```

---

## Notas

- Si necesitas agregar imágenes, colócalas en la carpeta `Imagenes/` y súbelas al repositorio.
- Si modificas la base de datos, recuerda exportar nuevamente el archivo `.sql` para mantenerlo actualizado.

---

## Licencia

Este proyecto es solo para fines educativos.
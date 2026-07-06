# ⚾ Pipeline ETL - Top Latino HR MLB

## 📖 Descripción

Este proyecto implementa un proceso ETL (Extract, Transform, Load) utilizando Python y PostgreSQL.

El pipeline extrae información de un archivo CSV con jugadores latinoamericanos de las Grandes Ligas, realiza un proceso de limpieza y transformación de datos, enriquece la información consultando la API oficial de MLB para obtener la cantidad real de jonrones de cada jugador y finalmente carga los datos en una base de datos relacional PostgreSQL.

---

## 🚀 Tecnologías utilizadas

- Python 3
- Pandas
- PostgreSQL
- psycopg2
- Requests
- python-dotenv

---

## 📂 Estructura del proyecto

```
Pipeline_ETL/
│
├── jugadores_mlb.csv
├── main.py
├── database.py
├── extract.py
├── transform.py
├── api.py
├── .env.example
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔄 Flujo ETL

### 1. Extract

- Lectura del archivo CSV mediante Pandas.
- Validación inicial del conjunto de datos.

### 2. Transform

- Eliminación de registros duplicados.
- Normalización de nombres.
- Conversión de fechas.
- Limpieza de caracteres especiales.
- Preparación de los datos para PostgreSQL.

### 3. Enrichment

- Consulta de la API oficial de MLB.
- Obtención del identificador único del jugador.
- Recuperación del total de jonrones de carrera.

### 4. Load

- Inserción en PostgreSQL.
- Uso de transacciones (`commit` y `rollback`).
- Modelo relacional con dos tablas.

---

## 🗄️ Modelo de Base de Datos

### Tabla: jugadores

| Campo | Tipo |
|--------|------|
| puesto | INT (PK) |
| nombre | VARCHAR |
| pais | VARCHAR |
| jonrones | INT |

### Tabla: detalles_jugadores

| Campo | Tipo |
|--------|------|
| puesto | INT (FK) |
| edad | INT |
| lugar_nacimiento | VARCHAR |
| debut_mlb | DATE |

Relación:

```
jugadores
    │
    │ 1 : 1
    │
detalles_jugadores
```

---

## ▶️ Cómo ejecutar el proyecto

### 1. Clonar el repositorio

```bash
git clone URL_DEL_REPOSITORIO
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar las variables de entorno

Crear un archivo `.env` utilizando como referencia el archivo `.env.example`.

Ejemplo:

```
DB_HOST=
DB_NAME=
DB_USER=
DB_PASSWORD=
DB_PORT=
```

### 4. Ejecutar

```bash
python main.py
```

---

## 📌 Características

- Extracción desde CSV.
- Limpieza y transformación de datos.
- Consumo de API REST.
- Integración con PostgreSQL.
- Modelo relacional.
- Uso de variables de entorno.
- Control de transacciones.

---

## 👨‍💻 Autor

Proyecto desarrollado por **Axel Dariel** como parte de mi portafolio de Ingeniería de Datos.

- **Linkedln:** https://www.linkedin.com/in/axel-dariel-perez-a28016316/
- **Correo:** axelp7223@gmail.com
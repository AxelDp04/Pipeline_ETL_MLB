import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()


def conectar_bd():
    conexion = None

    try:
        conexion = psycopg2.connect(
            host=os.getenv("DB_HOST"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            port=os.getenv("DB_PORT")
        )

        print("¡Conexión exitosa a PostgreSQL! La carretera de datos está abierta.")

    except Exception as error:
        print(f"❌ Error al intentar conectar a la base de datos: {error}")

    return conexion
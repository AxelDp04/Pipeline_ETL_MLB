from database import conectar_bd
from extract import leer_csv
from transform import transformar_datos, limpiar_nombre_api
from api import obtener_jonrones
import pandas as pd


conexion = conectar_bd()

if conexion is not None:

    df = leer_csv()

    if df is not None:

        df_limpio = transformar_datos(df)

        try:

            cursor = conexion.cursor()

            print("\n🗑️ Limpiando datos antiguos para evitar conflictos de duplicados...")

            cursor.execute(
                "TRUNCATE TABLE jugadores, detalles_jugadores RESTART IDENTITY CASCADE;"
            )

            print(
                f"🚀 Iniciando procesamiento rápido de los {len(df_limpio)} registros..."
            )

            for indice, fila in df_limpio.iterrows():

                nombre_original = str(fila["nombre"])

                nombre_api = limpiar_nombre_api(nombre_original)

                puesto_actual = int(fila["puesto"])

                jonrones = obtener_jonrones(nombre_api)

                print(
                    f"🔹 [{puesto_actual}] {nombre_original} -> {jonrones} HR cargados."
                )

                cursor.execute(
                    """
                    INSERT INTO jugadores
                    (puesto,nombre,pais,jonrones)
                    VALUES (%s,%s,%s,%s)
                    """,
                    (
                        puesto_actual,
                        nombre_original,
                        str(fila["pais"]),
                        int(jonrones)
                    )
                )

                cursor.execute(
                    """
                    INSERT INTO detalles_jugadores
                    (puesto,edad,lugar_nacimiento,debut_mlb)
                    VALUES (%s,%s,%s,%s)
                    """,
                    (
                        puesto_actual,
                        int(fila["edad"]),
                        str(fila["lugar_nacimiento"]),
                        None
                        if pd.isna(fila["debut_mlb"])
                        else fila["debut_mlb"].strftime("%Y-%m-%d")
                    )
                )

            conexion.commit()

            print(
                f"\n✅ ¡Pipeline finalizado con éxito! {len(df_limpio)} registros guardados."
            )

            cursor.close()

        except Exception as error:

            conexion.rollback()

            print(f"❌ Error durante la inserción: {error}")

        finally:

            conexion.close()

            print("🔌 Conexión cerrada correctamente.")
import pandas as pd

pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)


def leer_csv():

    try:

        df = pd.read_csv(
            "jugadores_mlb.csv",
            encoding="latin-1"
        )

        print("📋 ¡Archivo CSV leído con éxito!")
        print(f"📊 Cantidad de filas detectadas en el archivo: {len(df)}")

        return df

    except Exception as error:

        print(f"❌ Error al leer el archivo CSV: {error}")

        return None
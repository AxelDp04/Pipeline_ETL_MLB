import pandas as pd
import unicodedata


def limpiar_nombre_api(texto):

    texto_normalizado = unicodedata.normalize(
        'NFKD',
        texto
    )

    return "".join(
        c
        for c in texto_normalizado
        if not unicodedata.combining(c)
    )


def transformar_datos(df):

    print("\n----------------------------------------------------------------------------------------------------------------")

    print("\n----📄 Mostrando el DataFrame completo del archivo CSV:----")
    print(df)

    print("\n----------------------------------------------------------------------------------------------------------------")

    print("\n----📄 Mostrando los primeros 10 registros del DataFrame:----")
    print(df.head(10))

    print("\n----------------------------------------------------------------------------------------------------------------")

    df_limpio = df.drop_duplicates(
        subset=["puesto"],
        keep="first"
    )

    print("\n----📄 Mostrando el DataFrame limpio sin duplicados en la columna 'puesto':----")
    print(df_limpio)

    print("📊 Cantidad de filas después de eliminar duplicados:", len(df_limpio))
    print("Cantidad eliminada:", len(df) - len(df_limpio))

    print("\n----------------------------------------------------------------------------------------------------------------")

    df_limpio["nombre"] = df_limpio["nombre"].str.title()

    print("\n----📄 Mostrando los nombres corregidos (Ejemplo puestos 46 y 94):----")

    print(
        df_limpio.loc[
            df_limpio["puesto"].isin([46, 94]),
            ["puesto", "nombre"]
        ]
    )

    print("\n----------------------------------------------------------------------------------------------------------------")

    df_limpio["debut_mlb"] = pd.to_datetime(
        df_limpio["debut_mlb"],
        errors="coerce"
    )

    print("\n----📄 Verificando el tipo de datos de la columna debut_mlb:----")

    print(df_limpio["debut_mlb"].dtype)

    print("\n----------------------------------------------------------------------------------------------------------------")

    return df_limpio
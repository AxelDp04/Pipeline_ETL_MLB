import requests


def obtener_jonrones(nombre):

    jonrones_reales = 0

    try:

        url_busqueda = (
            f"https://statsapi.mlb.com/api/v1/people/search?names={nombre}"
        )

        respuesta_busqueda = requests.get(
            url_busqueda,
            timeout=4
        ).json()

        if respuesta_busqueda.get("people"):

            player_id = respuesta_busqueda["people"][0]["id"]

            url_stats = (
                f"https://statsapi.mlb.com/api/v1/people/{player_id}/stats?stats=career&group=hitting"
            )

            respuesta_stats = requests.get(
                url_stats,
                timeout=4
            ).json()

            if respuesta_stats.get("stats"):

                splits = respuesta_stats["stats"][0].get(
                    "splits",
                    []
                )

                if splits:

                    jonrones_reales = splits[0]["stat"].get(
                        "homeRuns",
                        0
                    )

    except Exception as error:

        print(f"⚠️ Error consultando API: {error}")

    return jonrones_reales
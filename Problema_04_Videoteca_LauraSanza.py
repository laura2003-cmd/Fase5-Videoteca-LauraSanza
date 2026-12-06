"""Fase 5 - Problema 4: conteo de títulos de una videoteca digital."""

# Cada fila contiene: [Título, Año de lanzamiento, Calificación (1 a 10), Género].
VIDEOTECA = [
    ["Horizonte azul", 2021, 8.5, "Drama"],
    ["Ruta del tiempo", 2019, 9.0, "Ciencia ficción"],
    ["Ecos de luna", 2024, 7.8, "Aventura"],
    ["Ciudad invisible", 2020, 8.0, "Suspenso"],
    ["Viento del sur", 2018, 6.9, "Comedia"],
    ["Destino norte", 2023, 9.2, "Acción"],
    ["Última estación", 2020, 7.9, "Drama"],
]

CALIFICACION_MINIMA = 8.0
ANIO_LIMITE = 2020


def contar_titulos(catalogo, calificacion_minima, anio_limite):
    """Cuenta los títulos que cumplen ambos criterios simultáneamente."""
    total = 0
    for pelicula in catalogo:
        anio = pelicula[1]
        calificacion = pelicula[2]
        if calificacion >= calificacion_minima and anio >= anio_limite:
            total += 1
    return total


def main():
    total = contar_titulos(VIDEOTECA, CALIFICACION_MINIMA, ANIO_LIMITE)
    print("VIDEOTECA DIGITAL - INFORME")
    print(f"Calificación mínima: {CALIFICACION_MINIMA}")
    print(f"Año límite: {ANIO_LIMITE}")
    print(f"Total de títulos que cumplen ambos criterios: {total}")


if __name__ == "__main__":
    main()

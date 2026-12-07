"""
Problema 4: Una videoteca digital almacena información de su catálogo
en una matriz con el siguiente formato:
4
[Título, Año de lanzamiento, Calificación (1 a 10), Género]
Se requiere identificar cuántos títulos cumplen con ciertos criterios de
popularidad y actualidad.
Requisitos de desarrollo
• Matriz:
Crear una matriz con al menos 7 títulos.
• Módulos:
Implementar una función que cuente la cantidad de títulos que
cumplan un conjunto de criterios.
• Lógica de negocio:
Contar los títulos que cumplan simultáneamente:
o Calificación mayor o igual a un umbral definido, y
o Año de lanzamiento mayor o igual a un año límite
establecido.

"""
Titulos = [
    ["Avengers", 2012, 8.0, "Acción"],
    ["Spiderman 1", 2002, 7.4, "Acción"],
    ["Spiderman 2", 2004, 7.5, "Acción"],
    ["Spiderman 3", 2007, 6.3, "Acción"],
    ["Spiderman No Way Home", 2021, 8.2, "Acción"],
    ["Titanic", 1997, 7.9, "Drama"],
    ["Joker", 2019, 8.4, "Drama"]
]


def buscar_peliculas(matriz, anio, clasificacion):

    encontradas = []

    for pelicula in matriz:

        if pelicula[1] >= anio and pelicula[2] >= clasificacion:
            encontradas.append(pelicula[0])

    return encontradas


resultado = buscar_peliculas(Titulos, 2010, 8.0)

print("Películas encontradas:")

for titulo in resultado:
    print(titulo)

print("Total de películas:", len(resultado))
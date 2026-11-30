# PROBLEMA 4: VIDEOTECA DIGITAL
# Fase 5 - Evaluacion Final POA
# Curso: Fundamentos de Programacion


# MATRIZ CON LA INFORMACION DE LAS PELICULAS

videoteca = [
    ["Avatar", 2009, 7.8, "Ciencia ficcion"],
    ["Soul", 2020, 8.0, "Animacion"],
    ["Dune", 2021, 8.5, "Ciencia ficcion"],
    ["Encanto", 2021, 7.2, "Animacion"],
    ["Oppenheimer", 2023, 8.9, "Drama"],
    ["Coco", 2017, 8.4, "Animacion"],
    ["Barbie", 2023, 7.0, "Comedia"]
]


#  FUNCION PARA CONTAR LAS PELICULAS
def contar_peliculas(matriz, calificacion_minima, anio_limite):

    contador = 0
    peliculas_encontradas = []

    # Recorrer todas las peliculas de la matriz
    for pelicula in matriz:

        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]

        # Verificar las dos condiciones
        if calificacion >= calificacion_minima and anio >= anio_limite:

            contador += 1
            peliculas_encontradas.append(titulo)

    return contador, peliculas_encontradas


# PROGRAMA PRINCIPAL

print("========================================")
print("       SISTEMA DE VIDEOTECA DIGITAL")
print("========================================")

# MOSTRAR LAS PELICULAS REGISTRADAS

print("\nPELICULAS REGISTRADAS:")
print("----------------------------------------")

for pelicula in videoteca:
    print("Titulo:", pelicula[0])
    print("Anio:", pelicula[1])
    print("Calificacion:", pelicula[2])
    print("Genero:", pelicula[3])
    print("----------------------------------------")


# ENTRADAS

print("\nCRITERIOS DE BUSQUEDA")

calificacion_minima = float(
    input("Ingrese la calificacion minima: ")
)

anio_limite = int(
    input("Ingrese el anio limite: ")
)



total, peliculas_encontradas = contar_peliculas(
    videoteca,
    calificacion_minima,
    anio_limite
)


# SALIDAS

print("\n========================================")
print("          INFORME DE RESULTADOS")
print("========================================")

print("Calificacion minima:", calificacion_minima)
print("Anio limite:", anio_limite)

print("\nPELICULAS QUE CUMPLEN LOS CRITERIOS:")

if total > 0:

    for titulo in peliculas_encontradas:
        print("-", titulo)

else:
    print("No se encontraron peliculas que cumplan los criterios.")

print("----------------------------------------")
print("TOTAL DE PELICULAS ENCONTRADAS:", total)
print("========================================")

print("\nPrograma finalizado correctamente.")

peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False],
}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3],
}
def mostrar_menu():
    menu = [" ------- Menu principal: -------\n",
"    1. Cupos por género\n",
"    2. Búsqueda de películas por rango de precio\n",
"    3. Actualizar precio de película\n",
"    4. Agregar película\n",
"    5. Eliminar película\n",
"    6. Salir\n"
    ]
    for opcion in menu:
        print(opcion)

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opcion (1-6):"))
            if opcion < 1 or opcion > 6:
                print("Opcion no valida. Intente nuevamente.")
                return -1
            return opcion
        except ValueError:
            print("Ingrese un numero entero valido")
            return -1

def validar_titulo(titulo):
    return len(titulo) != 0 

def validar_genero(genero):
    return len(genero) > 0 

def validar_duracion(duracion):
        try:
            duracion = int(duracion)
            if duracion <= 0:
                return False
            else:
                return True
        except ValueError:
            return False

def validar_clasificacion(clasificacion):
    return clasificacion.upper() in ["A, B, C"]

def validar_idioma(idioma):
    return len(idioma) != 0

def validar_es_3d(es_3d):
    return es_3d.lower() in ["s,n"]

def validar_precio(precio):
    try:
        precio = int(precio)
        if precio > 0:
            return False
        else:
            return True
    except ValueError:
        return False

def validar_cupos(cupos):
    try:
        cupos = int(cupos) 
        if cupos >= 0:
            return False
        else:
            return True
    except ValueError:
        return False
    
def cupos_genero(peliculas, cartelera, genero):
    total_cupos_genero = 0 
    for pelicula in  peliculas:
        if peliculas [pelicula][1].upper() == genero.upper():
            cupos = cartelera[pelicula][1]
            total_cupos_genero += cupos
        if total_cupos_genero != 0:
            print (f"Cantidad de cupos disponibles: {total_cupos_genero}")
        else:
            print("No hay cupos disponibles")
        
def busqueda_precio(peliculas, cartelera, p_min,p_max):
    resultados = []
    try:
        p_min = int(p_min)
        p_max = int(p_max)
        if p_min < 0 or p_max < 0 or p_min > p_max:
            print("Valores no validos")
            return
    except ValueError:
        print("Debe ingresar valores enteros")
        return 
    for pelicula in peliculas:
        precio = cartelera [pelicula][0]
        cupos = cartelera [pelicula][1]
        if cupos != 0 and precio >= p_min and precio <= p_max:
            titulo = peliculas [pelicula][0]
            resultados.append(titulo +"--"+ pelicula)

    resultados.sort()

    if len(resultados) == 0:
        print("No hay películas en ese rango de precios.")
        return
    
    print(f"Resultado de busqueda en rango [{p_min} - {p_max}]")

    for resultado in resultados:
        print(resultado)

def buscar_codigo(peliculas, cartelera, codigo):
    return codigo in peliculas

def validar_codigo(codigo):
    return len(codigo) > 0

def actualizar_precio(peliculas, cartelera, codigo, precio):

    if not buscar_codigo(peliculas, cartelera, codigo):
        return False

    if not validar_precio(precio):
        return False

    cartelera[codigo][1] = precio
    return True       

def agregar_pelicula(peliculas, cartelera, codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
    
    if buscar_codigo(peliculas, cartelera, codigo):
        return False
    
    codigo = codigo.upper()

    peliculas[codigo] = [
        titulo,
        genero,
        int(duracion),
        clasificacion,
        idioma,
        es_3d == "s"
    ]

    cartelera[codigo] = [
        int(precio),
        int(cupos)
    ]

    return True

def eliminar_pelicula(peliculas, cartelera, codigo):
    if not buscar_codigo(peliculas, cartelera, codigo):
        return False
    
    del peliculas[codigo]
    del cartelera[codigo]
    return True

def main():
    peliculas = {}
    cartelera = {}

    opcion = 0 

    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()
        match opcion:
            case 1:
                if len(peliculas) == 0:
                    print("\nNo hay peliculas\n")
                else:
                    genero = input("Ingrese género a consultar: ")
                    cupos_genero(peliculas, cartelera, genero) 
            case 2:
                if len(peliculas) == 0:
                    print("\nNo hay peliculas\n")
                else:
                    p_min = input("Ingrese precio mínimo: ")
                    p_max = input("Ingrese precio máximo: ")
                    busqueda_precio(peliculas, cartelera, p_min, p_max)
            case 3:
                if len(peliculas) == 0:
                    print("\nNo hay peliculas\n")
                else:
                    pregunta = True
                    while pregunta:
                        codigo = input("Ingrese código de película: ").strip().upper()
                        precio = input("Ingrese nuevo precio: ")
                        if not validar_precio(precio):
                            print("¡Precio no valido!")
                            continue
                        if actualizar_precio(peliculas, cartelera, codigo, precio):
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                        pregunta = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower() == "s"
            case 4:
                codigo = input("Ingrese código de película: ").strip().upper()
                if buscar_codigo(peliculas, cartelera, codigo):
                    print("¡Codigo ya existente!")
                    continue
                if not validar_codigo(codigo):
                    print("¡Codigo valido!")
                    continue
                titulo = input("Ingrese título: ").strip()
                if not validar_titulo(titulo):
                    print("¡Titulo no valido!")
                    continue                
                genero = input("Ingrese género: ").strip()
                if not validar_genero(genero):
                    print("¡Género no valido!")
                    continue 

                duracion = input("Ingrese duración (minutos): ")
                if not validar_duracion(duracion):
                    print("¡Duración no valida!")
                    continue                     

                clasificacion = input("Ingrese clasificación: ").strip() 
                if not validar_clasificacion(clasificacion):
                    print("¡Clasificación no valida!")
                    continue

                idioma = input("Ingrese idioma: ").strip()
                if not validar_idioma(idioma):
                    print("¡Idioma no valido!")
                    continue

                es_3d = input("¿Es 3D? (s/n): ")
                if not validar_es_3d(es_3d):
                    print("¡Respuesta no valida!")
                    continue

                precio = input("Ingrese precio: ") 
                if not validar_precio(precio):
                    print("¡Precio no valido!")
                    continue

                cupos = input("Ingrese cupos: ")
                if not validar_cupos(cupos):
                    print("¡Cupos no validos!")
                    continue 

                if agregar_pelicula(peliculas, cartelera, codigo, titulo, genero, duracion, clasificacion, idioma, es_3d, precio, cupos):
                    print("Película agregada")
                else:
                    print("El código ya existe")   
            case 5:
                if len(peliculas) == 0:
                    print("\nNo hay peliculas\n")
                else:
                    codigo = input("Ingrese codigo de pelicula a eliminar: ").strip().upper()
                    if eliminar_pelicula(peliculas, cartelera, codigo):
                        print("Película eliminada")
                    else:
                        print("El código no existe")
            case 6:
                print("Programa finalizado.") 

main()



    


            







        



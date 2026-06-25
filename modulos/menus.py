import copy
from modulos import validaciones
from modulos import busquedas
from modulos import funciones_json
from modulos import inputs
from modulos import modificaciones
from modulos import mostrar_datos
from modulos import filtros




def generar_menu_opciones (opc1, opc2, opc3, opc4, opc5, opc6, opc7, opc8)->str:
    return f'''
    1- {opc1}
    2- {opc2}
    3- {opc3}
    4- {opc4}
    5- {opc5}
    6- {opc6}
    7- {opc7}
    8- {opc8}
    '''

def capsule_corp_menu ():
    bandera = True
    dato_extraidos = False
    print('''
    --------------------------------------------------
    NOTA: Los cambios se guardan al salir del programa
    --------------------------------------------------''')

    while bandera == True:
        print("\n --- OPCIONES DEL MENU --- ")
        print(generar_menu_opciones("Traer datos y guardarlos", "Listar a los personajes de alguna raza en específico", "Modificar personaje", "Eliminar personaje por nombre",
                              "Ordenar la lista de personajes", "Personaje que más cantidad de técnicas tenga", "Personaje que más menos cantidad de transformaciones tenga",
                              "Guardar y Salir"))
        
        opciones = validaciones.validar_ingreso_rango(1,8, "Ingrese una opcion: ")

        if opciones == 1:
            print("\n --- DATOS EXTRAIDOS EXITOSAMENTE ---")
            datos = funciones_json.leer_json()
            dato_extraidos = True
        elif opciones != 0 and dato_extraidos == False:
            print("\n --- PRIMERO DEBE TRAER LOS DATOS ---")
        elif opciones == 2:
            print("\n --- FILTRAR POR RAZA --- ")

            lista_razas = busquedas.obtener_values(datos, "raza")
            print(f"\nRAZAS EN LA BASE DE DATOS: {modificaciones.listar_a_texto(lista_razas)}\n")

            opc_raza = inputs.pedir_valor_existente(datos, "raza" , "Ingrese la raza que quiere ver (o 'salir' para volver hacia atras): ")
            if opc_raza != None:
                print("---------------------")
                mostrar_datos.mostrar_datos_filtrados(datos, opc_raza, "raza")
            else:
                print("\n Volviendo al menu principal... ")
        elif opciones == 3:
            print("\n --- MODIFICAR PERSONAJE --- \n")
            nombre_guerrero = inputs.pedir_valor_existente(datos, "nombre", "Ingrese el nombre del personaje a modificar (o 'salir' para volver hacia atras): ")
            if nombre_guerrero != None:
                bandera_2 = True
                nombre_eleguido = busquedas.buscar_diccionario(datos, nombre_guerrero, "nombre")
                while bandera_2:
                    dato_a_modificar = input("Ingrese el dato a modificar (o 'salir' para volver al menu principal: ")
                    if inputs.preguntar_salir(dato_a_modificar) == True:
                        bandera_2 = False
                        print("\n Volviendo al menu principal... ")
                    elif validaciones.determinar_key(datos, dato_a_modificar):
                        dato_valido = inputs.pedir_dato_validado(dato_a_modificar, "nivel_poder", "edad", "Ingrese un dato: ")
                        modificaciones.modificar_dato_diccionario(nombre_eleguido, dato_a_modificar, dato_valido)
                        print("\n --- PERSONAJE MODIFICADO --- \n")
                        mostrar_datos.mostrar_diccionario(nombre_eleguido)
                        bandera_2 = False
                    else:
                        print("\n El dato ingresado para modificar no existe \n")
            else:
                print("\n Volviendo al menu principal... ")
        elif opciones == 4:
            print("\n --- ELIMINAR PERSONAJE --- \n")
            nombre_a_eliminar = inputs.pedir_valor_existente(datos, "nombre", "Ingrese el nombre del personaje a eliminar (o 'salir' para volver hacia atras): ")
            if nombre_a_eliminar != None:
                nombre_eliminado = busquedas.buscar_diccionario(datos, nombre_a_eliminar, "nombre")
                print("\n --- PERSONAJE ELIMINADO --- \n")
                mostrar_datos.mostrar_diccionario(nombre_eliminado)
                modificaciones.eliminar_lista(datos, "nombre", nombre_a_eliminar)
                
        elif opciones == 5:
            print("\n --- ORDENAR PERSONAJES --- \n")
            datos_copia = datos.copy()
            lista_de_criterios = filtros.filtrar_keys(datos_copia[0], "nombre", "raza", "edad")
            print(f"\n --- CRITERIOS DE FILTROS DISPONIBLES: {modificaciones.listar_a_texto(lista_de_criterios)}\n")
            ordenar_pesonaje = inputs.determinar_lista_filtrada(lista_de_criterios, "Ingrese el tipo de dato por el cual quiere ordenar la lista: ")
            modificaciones.ordenar_lista_descente(datos_copia, ordenar_pesonaje)
            mostrar_datos.mostrar_lista(datos_copia)

        elif opciones == 6:
            print("\n --- PERSONAJE/S CON MAYOR CANTIDAD DE TECNICAS --- \n")
            mayor_tecnicas = busquedas.obtener_mayor_cantidad(datos, "tecnicas")
            mostrar_datos.mostrar_por_cantidad(datos, "tecnicas", mayor_tecnicas)
            
        elif opciones == 7:
            print("\n ---- PEROSNAJE/S CON MENOR CANTIDAD DE TRANFORMACIONES --- \n")
            menor_tranformaciones = busquedas.obtener_menor_cantidad(datos, "transformaciones")
            mostrar_datos.mostrar_por_cantidad(datos, "transformaciones", menor_tranformaciones)

        else:
            print("\n --- GURDANDO DATOS... ---")
            funciones_json.guardar_en_json(datos)
            bandera = False
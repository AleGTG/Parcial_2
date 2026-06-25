from modulos.validaciones import comparar_valores
from modulos.contadores import contar_lista

def buscar_elemento(lista:list, dato)->bool:
    '''
    Brief: Recorre una lista y determina si el dato recibido
    se encuentra dentro de ella utilizando la función
    comparar_valores para realizar la comparacion

    lista: lista que será recorrida en busca del dato

    dato: valor que se desea buscar dentro de la lista

    return: retorna True si el dato se encuentra en la lista,
    caso contrario retorna False
 
    '''
    bandera = False
    for elemento in lista:
        if comparar_valores(elemento, dato):
            bandera = True
    return bandera

def obtener_values(lista:list, key:str)->list:
    '''
    Brief: Recorre una lista de diccionarios y obtiene todos los
    valores unicos asociados a la clave indicada

    lista: lista de diccionarios que será recorrida

    key: clave cuyo valor se desea obtener de cada diccionario

    return: retorna una lista con los valores unicos encontrados
    para la clave especificada
    '''

    valores = []
    for diccionario in lista:
        if buscar_elemento(valores, diccionario[key]) == False:
            valores.append(diccionario[key])
    return valores

def buscar_diccionario(lista:list, dato:int, key:str):
    '''
    Brief: Recorre una lista de diccionarios y busca el primer
    diccionario cuyo valor asociado a la clave indicada coincida
    con el dato recibido

    lista: lista de diccionarios que sera recorrida.

    dato: valor que se utilizará para realizar la busqueda

    key: clave que identifica el valor a comparar dentro de cada
    diccionario

    return: retorna el diccionario encontrado si existe una
    coincidencia. En caso contrario retorna None
    '''

    retorno = None
    for diccionario in lista:
        if comparar_valores(diccionario[key], dato) == True:
            retorno = diccionario

    return retorno

def obtener_keys (diccionario:dict)->list:
    '''
    Brief: Recorre un diccionario y almacena todas sus claves
    en una lista

    diccionario: diccionario del cual se obtendrán las claves

    return: retorna una lista que contiene todas las claves
    presentes en el diccionario
    '''
    lista_keys = []
    for clave in diccionario:
        lista_keys.append(clave)
    return lista_keys

def obtener_mayor_cantidad(lista:list, key:str)->int:
    '''
    Brief: Recorre una lista de diccionarios y determina la mayor
    cantidad de elementos presentes en la lista asociada a la clave
    indicada

    lista: lista de diccionarios que sera recorrida

    key: clave cuyo valor debe ser una lista y cuya cantidad de
    elementos sera evaluada

    return: retorna la mayor cantidad de elementos encontrada entre
    todas las listas asociadas a la clave especificada
    '''
    mayor = contar_lista(lista[0][key])
    for diccionario in lista:
        cantidad = contar_lista(diccionario[key])
        if cantidad > mayor:
            mayor = cantidad
    return mayor

def obtener_menor_cantidad(lista:list, key:str)->int:
    '''
    Brief: Recorre una lista de diccionarios y determina la menor
    cantidad de elementos presentes en la lista asociada a la clave
    indicada

    lista: lista de diccionarios que sera recorrida

    key: clave cuyo valor debe ser una lista y cuya cantidad de
    elementos sera evaluada

    return: retorna la menor cantidad de elementos encontrada entre
    todas las listas asociadas a la clave especificada
    '''

    menor = contar_lista(lista[0][key])
    for elemento in lista:
        cantidad = contar_lista(elemento[key])
        if cantidad < menor:
            menor = cantidad
    return menor
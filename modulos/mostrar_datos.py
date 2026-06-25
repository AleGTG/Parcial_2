from modulos.modificaciones import listar_a_texto
from modulos.contadores import contar_lista
from modulos.validaciones import comparar_valores


def mostrar_lista (lista:list)->None:
    '''
    Brief: Recorre una lista de diccionarios y muestra el contenido
    de cada uno utilizando la función mostrar_diccionario

    lista: lista de diccionarios cuyos elementos seran mostrados

    return: no retorna ningun valor
    '''

    for diccionario in lista:
        mostrar_diccionario(diccionario)
        print("-------------------------------")

def mostrar_diccionario(diccionario:dict)->None:
    '''
    Brief: Recorre un diccionario y muestra en pantalla cada una
    de sus claves y valores. Si encuentra un diccionario anidado,
    lo recorre de forma recursiva. Si encuentra una lista, la
    convierte a texto mediante la función listar_a_texto

    diccionario: diccionario cuyos datos seran mostrados

    return: no retorna ningun valor
    '''

    for clave in diccionario:
        if type(diccionario[clave]) == dict:
            mostrar_diccionario(diccionario[clave])

        elif type(diccionario[clave]) == list:
            print(f"{clave}: {listar_a_texto(diccionario[clave])}")

        else:
            print(f"{clave}: {diccionario[clave]}")

def mostrar_datos_filtrados(lista:list, dato, key:str)->None:
    '''
    Brief: Recorre una lista de diccionarios y muestra aquellos
    cuyos valores asociados a la clave indicada coincidan con el
    dato recibido

    lista: lista de diccionarios que sera recorrida

    dato: valor que sera utilizado para realizar la comparacion

    key: clave que identifica el valor a comparar dentro de cada
    diccionario

    return: no retorna ningun valor
    '''
    for diccionario in lista:
        if comparar_valores(diccionario[key], dato) == True:
            mostrar_diccionario(diccionario)
            print("-------------------------------")

def mostrar_por_cantidad(lista:list, key:str, cantidad:int)->None:
    '''
    Brief: Recorre una lista de diccionarios y muestra aquellos
    elementos cuya cantidad de elementos asociados a la clave
    indicada coincida con la cantidad recibida

    lista: lista de diccionarios que sera recorrida

    key: clave cuyo valor debe ser una lista y cuya cantidad de
    elementos sera evaluada

    cantidad: cantidad de elementos que se utilizará como criterio
    para mostrar los diccionarios

    return: no retorna ningun valor
    '''

    for elemento in lista:
        if contar_lista(elemento[key]) == cantidad:
            mostrar_diccionario(elemento)
            print("---------------------")
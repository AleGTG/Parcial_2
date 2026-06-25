from modulos.validaciones import comparar_valores


def listar_a_texto(lista:list)->str:
    '''
    Brief: Recorre una lista y genera una cadena de texto con
    todos sus elementos separados por comas

    lista: lista cuyos elementos serán convertidos a texto y
    concatenados

    return: retorna una cadena que contiene todos los elementos
    de la lista separados por ", "
    '''

    resultado = ""

    for i in range(len(lista)):
        resultado += str(lista[i])

        if i < len(lista) - 1:
            resultado += ", "

    return resultado

def modificar_dato_diccionario(diccionario:dict, key:str, valor)->None:
    '''
    Brief: Modifica el valor asociado a una clave específica
    dentro de un diccionario

    diccionario: diccionario que sera modificado

    key: clave cuyo valor sera actualizado

    valor: nuevo valor que se asignara a la clave indicada

    return: no retorna ningun valor
    '''

    diccionario[key] = valor

def eliminar_lista(lista:list, key:str, dato)->None:
    '''
    Brief: Recorre una lista de diccionarios y elimina el primer
    elemento cuyo valor asociado a la clave indicada coincida con
    el dato recibido

    lista: lista de diccionarios de la cual se eliminara un
    elemento

    key: clave que identifica el valor que sera comparado para
    determinar qué elemento eliminar

    dato: valor utilizado para realizar la comparacion

    return: no retorna ningun valor
    '''


    for i in range(len(lista)):
        if comparar_valores(lista[i][key], dato):
            lista.pop(i)
            break

def ordenar_lista_descente(lista:list, key):
    '''
    Brief: Ordena una lista de diccionarios de forma descendente
    segun los valores asociados a la clave indicada

    lista: lista de diccionarios que sera ordenada

    key: clave cuyos valores seran utilizados como criterio de
    ordenamiento

    return: no retorna ningun valor, ya que modifica la lista
    original
    '''

    for i in range(len(lista) -1):
        for j in range(i + 1, len(lista)):
            if lista[i][key] < lista[j][key]:

                aux = lista[i]
                lista[i] = lista[j]
                lista[j] = aux
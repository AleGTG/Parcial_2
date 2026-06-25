
def contar_lista (lista:list)->int:
    '''
    Brief: Recorre una lista y cuenta la cantidad de elementos
    que contiene

    lista: lista cuyos elementos serán contados

    return: retorna la cantidad total de elementos presentes
    en la lista
    '''

    contador = 0
    for i in range(len(lista)):
        contador += 1
    return contador
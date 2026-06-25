from modulos.busquedas import obtener_keys


def filtrar_keys(diccionario:dict, key_1:str, key_2:str, key_3:str)->list:
    '''
    Brief: Recorre las claves de un diccionario y almacena en una
    lista aquellas que coincidan con alguna de las claves recibidas
    por parametro

    diccionario: diccionario del cual se obtendrán las claves a
    evaluar

    key_1: primera clave a buscar

    key_2: segunda clave a buscar

    key_3: tercera clave a buscar

    return: retorna una lista con las claves encontradas que
    coincidan con alguna de las claves especificadas
    '''

    lista_keys = obtener_keys(diccionario)
    lista_filtrada = []
    for clave in lista_keys:
        if clave == key_1 or clave == key_2 or clave == key_3:
            lista_filtrada.append(clave)
    return lista_filtrada
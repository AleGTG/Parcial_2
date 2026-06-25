

def validar_ingreso_rango(min:int, max:int, mensaje:str)->int:
    '''
    Brief: Solicita al usuario el ingreso de un numero y valida
    que sea numerico mediante la funcion validar_numero y que 
    se encuentre dentro del rango especificado

    min: valor minimo permitido para el ingreso

    max: valor maximo permitido para el ingreso

    mensaje: texto que se mostrará al solicitar el dato

    return: retorna el numero ingresado convertido a entero una
    vez que ha sido validado
    '''


    opciones = input(mensaje + f"({min}-{max}): ")
    while validar_numero(opciones) == False or int(opciones) < min or int(opciones) > max:
        opciones = (input(f"ERROR!!!: {mensaje}"))
    return int(opciones)

def determinar_value(lista:list, dato:str, key:str)->bool:
    '''
    Brief: Recorre una lista de diccionarios y verifica si existe
    al menos un elemento cuyo valor asociado a la clave indicada
    coincida con el dato recibido

    lista: lista de diccionarios que sera recorrida

    dato: valor que se desea buscar

    key: clave cuyo valor sera utilizado para realizar la
    comparacion

    return: retorna True si encuentra una coincidencia. En caso
    contrario retorna False
    '''

    bandera = False
    for diccionario in lista:
        if comparar_valores(diccionario[key], dato) == True:
            bandera = True
    return bandera

def determinar_key (lista:list, key)->bool:
    '''
    Brief: Recorre una lista de diccionarios y verifica si la
    clave recibida existe en alguno de ellos

    lista: lista de diccionarios que sera recorrida

    key: clave que se desea buscar

    return: retorna True si la clave existe en al menos uno de
    los diccionarios de la lista. En caso contrario retorna False
    '''

    bandera = False
    for diccionario in lista:
        for clave in diccionario:
            if clave == key:
                bandera = True
    return bandera

def comparar_valores (valor_1, valor_2)->bool:
    '''
    Brief: Compara dos valores. Si ambos son cadenas de texto,
    realiza una comparacion sin distinguir entre mayusculas y
    minusculas. Para cualquier otro tipo de dato, realiza una
    comparación directa

    valor_1: primer valor que sera comparado

    valor_2: segundo valor que sera comparado

    return: retorna True si los valores son equivalentes segun el
    criterio de comparación utilizado. En caso contrario retorna
    False
    '''
    
    retorno = None
    if type(valor_1) == str and type(valor_2) == str:
        retorno = valor_1.lower() == valor_2.lower()
    else:
        retorno = valor_1 == valor_2
    return retorno

def validar_numero(string: str) -> bool:
    '''
    Brief: Verifica mediante codigos ASCII si una cadena de
    caracteres está compuesta unicamente por dígitos numericos

    string: cadena de caracteres que sera validada

    return: retorna True si la cadena contiene exclusivamente
    numeros. En caso contrario, o si la cadena esta vacia,
    retorna False
    '''
    bandera = True
    if len(string) == 0:
        bandera = False
        
    for i in range(len(string)):
        numero = ord(string[i])
        if numero < 48 or numero > 57: 
            bandera = False  
            
    return bandera

def determinar_texto(string: str) -> bool:
    '''
    Brief: Verifica que una cadena de caracteres este compuesta
    unicamente por letras y espacios

    string: cadena de caracteres que será validada

    return: retorna True si la cadena contiene solamente letras
    y espacios. En caso contrario, o si la cadena esta vacía,
    retorna False
    '''

    bandera = True

    if len(string) == 0:
        bandera = False

    for i in range(len(string)):
        caracter = string[i]

        mayuscula = caracter >= 'A' and caracter <= 'Z'
        minuscula = caracter >= 'a' and caracter <= 'z'
        espacio = caracter == ' '

        if mayuscula == False and minuscula == False and espacio == False:
            bandera = False

    return bandera

def validar_espacio_inicial (texto:str, mensaje_error:str):
    '''
    Brief: Verifica que el texto ingresado no comience con un
    espacio en blanco. En caso de que lo haga, solicita un nuevo
    ingreso hasta obtener un texto válido.

    texto: cadena de caracteres que sera validada

    mensaje_error: mensaje que se mostrara al usuario cuando el
    texto ingresado comience con un espacio

    return: retorna el texto validado sin espacios al inicio
    '''

    while len(texto) > 0 and texto[0] == " ":
        texto = input(f"ERROR!!! {mensaje_error}")
    return texto



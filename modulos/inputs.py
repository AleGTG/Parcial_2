from modulos.busquedas import buscar_elemento
from modulos.validaciones import determinar_value
from modulos.validaciones import determinar_texto
from modulos.validaciones import validar_espacio_inicial
from modulos.validaciones import validar_numero

def preguntar_salir(texto:str)->bool:
    '''
    Brief: Determina si el texto ingresado corresponde a la
    palabra "salir", sin distinguir entre mayusculas y minusculas

    texto: cadena de caracteres que será evaluada

    return: retorna True si el texto ingresado es "salir".
    En caso contrario retorna False
    '''

    bandera = False
    if texto.lower() == "salir":
        bandera = True
    return bandera

def pedir_valor_existente(lista:list, key:str, mensaje:str)-> str|None:
    '''
    Brief: Solicita al usuario un valor y verifica que exista
    dentro de los valores asociados a la clave indicada en la
    lista de diccionarios. Tambien permite cancelar la operacion
    ingresando la palabra "salir"

    lista: lista de diccionarios que será utilizada para validar
    la existencia del valor ingresado

    key: clave cuyos valores seran utilizados para realizar la
    validacion

    mensaje: texto que se mostrara al solicitar el ingreso del
    dato

    return: retorna el valor ingresado si existe dentro de los
    datos validados. Si el usuario ingresa "salir", retorna None
    '''
    bandera = True
    dato = input(mensaje)
    while bandera == True:
        if preguntar_salir(dato) == True:
            bandera = False
            dato = None
        elif determinar_value(lista, dato, key) == True:
            bandera = False
        else:
            dato = input(f"ERROR!!! {mensaje}")
    return dato



def determinar_lista_filtrada(lista:list, mensaje:str)->str:
    '''
    Brief: Solicita al usuario un elemento y valida que este
    se encuentre dentro de la lista recibida por parámetro

    lista: lista que sera utilizada para verificar la existencia
    del elemento ingresado

    mensaje: texto que se mostrara al solicitar el ingreso del
    elemento

    return: retorna el elemento ingresado una vez que ha sido
    validado y se encuentra presente en la lista
    '''

    elemento = input(mensaje)
    while buscar_elemento(lista, elemento) == False:
        elemento = input(f"ERROR!!! {mensaje}")
    return elemento

def pedir_dato_validado(key:str, key_int_1:str, key_int_2:str, mensaje:str):
    '''
    Brief: Solicita al usuario un dato y lo valida segun el tipo
    de informacion asociado a la clave recibida. Permite validar
    datos numericos, datos de texto y evitar que el ingreso
    comience con espacios

    key: clave que identifica el dato que será validado

    key_int_1: primera clave cuyos valores deben ser numericos

    key_int_2: segunda clave cuyos valores deben ser numericos

    mensaje: texto que se mostrara al solicitar el ingreso del
    dato

    return: retorna el dato validado. Si la clave corresponde a
    un campo numerico retorna un entero. En caso contrario
    retorna una cadena de caracteres
    '''

    nuevo_dato = input(mensaje)
    nuevo_dato = validar_espacio_inicial(nuevo_dato, "No puede iniciar con espacios: ")
    if key == key_int_1 or key == key_int_2:
        while validar_numero(nuevo_dato) == False:
            nuevo_dato = input(f"ERROR!!! Ingrese un numero: ")
        nuevo_dato = int(nuevo_dato)
    else:
        while determinar_texto(nuevo_dato) == False:
            nuevo_dato = input(f"ERROR!!! Ingrese texto: ")
    return nuevo_dato



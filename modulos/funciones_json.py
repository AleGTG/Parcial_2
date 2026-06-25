import json

def leer_json ():
    '''
    Brief: Abre el archivo JSON ubicado en la carpeta "datos",
    carga su contenido y lo almacena en una estructura de datos
    de Python

    return: Retorna los datos leidos desde el archivo
    "dragon_ball.json"
    '''

    with open("datos/dragon_ball.json","r") as archivo:
        datos = json.load(archivo)
        return datos


def guardar_en_json(datos):
    '''
    Brief: Guarda en el archivo JSON el contenido recibido por
    parametro, sobrescribiendo los datos existentes

    datos: Estructura de datos que será convertida a formato JSON
    y almacenada en el archivo "dragon_ball.json"

    return: No retorna ningun valor
    '''

    with open("datos/dragon_ball.json","w") as archivo:
        json.dump(datos, archivo, indent=4)
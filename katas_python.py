"""
PROYECTO LÓGICA: Katas de Python
Data & Analytics · Módulo 5: Python · thePower

Autor: Ingeniero

Cada ejercicio va encabezado por un comentario con su enunciado.
El enunciado oficial salta del ejercicio 34 al 36 (no hay ejercicio 35),
así que se mantiene la misma numeración.

Los ejercicios 8, 11, 31, 38, 39 y 41 piden datos por teclado con input().
"""

# Los import van al principio del archivo y solo una vez
import math                      # Ejercicio 40: el número pi
from functools import reduce     # Ejercicios 17, 22, 23 y 24



# ==============================================================================
# Ejercicio 1
# Escribe una función que reciba una cadena de texto como parámetro y devuelva
# un diccionario con las frecuencias de cada letra en la cadena. Los espacios
# no deben ser considerados.
# ==============================================================================

def frecuencia_letras(texto):
    """Cuenta cuántas veces aparece cada letra en un texto, sin contar los espacios.

    Args:
        texto (str): El texto que se quiere analizar.

    Returns:
        dict: Diccionario con cada letra como clave y su número de apariciones como valor.
    """
    # Diccionario vacío donde iré guardando cuántas veces sale cada letra
    frecuencias = {}

    for letra in texto:
        # Los espacios no se cuentan
        if letra != " ":
            if letra in frecuencias:
                # Si la letra ya estaba, le sumo 1
                frecuencias[letra] = frecuencias[letra] + 1
            else:
                # Si es la primera vez que aparece, empieza en 1
                frecuencias[letra] = 1

    return frecuencias


# Prueba
print(frecuencia_letras("hola mundo"))



# ==============================================================================
# Ejercicio 2
# Dada una lista de números, obtén una nueva lista con el doble de cada valor.
# Usa la función map().
# ==============================================================================

def doble(numero):
    """Calcula el doble de un número.

    Args:
        numero (int o float): El número que se quiere duplicar.

    Returns:
        int o float: El número multiplicado por 2.
    """
    return numero * 2


numeros = [1, 2, 3, 4, 5]

# map() aplica la función doble a cada número de la lista
# list() convierte el resultado de map en una lista
numeros_doble = list(map(doble, numeros))

print(numeros_doble)



# ==============================================================================
# Ejercicio 3
# Escribe una función que tome una lista de palabras y una palabra objetivo
# como parámetros. La función debe devolver una lista con todas las palabras
# de la lista original que contengan la palabra objetivo.
# ==============================================================================

def buscar_palabras(lista_palabras, palabra_objetivo):
    """Busca las palabras de una lista que contienen una palabra objetivo.

    Args:
        lista_palabras (list): Lista de palabras donde buscar.
        palabra_objetivo (str): Palabra que se quiere encontrar dentro de las otras.

    Returns:
        list: Las palabras que contienen la palabra objetivo.
    """
    resultado = []

    for palabra in lista_palabras:
        # "in" comprueba si un texto está dentro de otro
        if palabra_objetivo in palabra:
            resultado.append(palabra)

    return resultado


# Prueba
palabras = ["casa", "casamiento", "perro", "caseta", "mi casa"]
print(buscar_palabras(palabras, "casa"))



# ==============================================================================
# Ejercicio 4
# Genera una función que calcule la diferencia entre los valores de dos
# listas. Usa la función map().
# ==============================================================================

def restar(a, b):
    """Resta dos números.

    Args:
        a (int o float): El primer número.
        b (int o float): El número que se resta.

    Returns:
        int o float: El resultado de a - b.
    """
    return a - b


def diferencia_listas(lista1, lista2):
    """Calcula la diferencia elemento a elemento entre dos listas con map().

    Args:
        lista1 (list): Lista de números de la que se resta.
        lista2 (list): Lista de números que se restan.

    Returns:
        list: Lista con la resta de cada pareja de elementos.
    """
    # map() con dos listas coge un elemento de cada una a la vez:
    # restar(10, 1), restar(20, 2), restar(30, 3)...
    return list(map(restar, lista1, lista2))


# Prueba
print(diferencia_listas([10, 20, 30], [1, 2, 3]))



# ==============================================================================
# Ejercicio 5
# Escribe una función que tome una lista de números como parámetro y un valor
# opcional nota_aprobado, que por defecto es 5. La función debe calcular la
# media de los números en la lista y determinar si la media es mayor o igual
# que nota_aprobado. Si es así, el estado será "aprobado", de lo contrario,
# será "suspenso". La función debe devolver una tupla que contenga la media y
# el estado.
# ==============================================================================

def calcular_media(numeros, nota_aprobado=5):
    """Calcula la media de una lista y dice si está aprobada o suspensa.

    Args:
        numeros (list): Lista de notas.
        nota_aprobado (int o float, opcional): Nota mínima para aprobar. Por defecto es 5.

    Returns:
        tuple: Una tupla (media, estado), donde estado es "aprobado" o "suspenso".
    """
    # nota_aprobado=5 significa que si no me lo pasan, vale 5
    media = sum(numeros) / len(numeros)

    if media >= nota_aprobado:
        estado = "aprobado"
    else:
        estado = "suspenso"

    # Devuelvo una tupla con los dos valores
    return (media, estado)


# Pruebas
print(calcular_media([4, 6, 7]))                 # usa el 5 por defecto
print(calcular_media([4, 6, 7], nota_aprobado=7))  # cambio la nota de aprobado



# ==============================================================================
# Ejercicio 6
# Escribe una función que calcule el factorial de un número de manera
# recursiva.
# ==============================================================================

def factorial(n):
    """Calcula el factorial de un número de forma recursiva.

    Args:
        n (int): Número entero mayor o igual que 0.

    Returns:
        int: El factorial de n.
    """
    # Caso base: el factorial de 0 y de 1 es 1. Aquí la función deja de llamarse a sí misma
    if n == 0 or n == 1:
        return 1
    # Caso recursivo: 5! = 5 * 4!
    return n * factorial(n - 1)


# Prueba
print(factorial(5))  # 5 * 4 * 3 * 2 * 1 = 120



# ==============================================================================
# Ejercicio 7
# Genera una función que convierta una lista de tuplas a una lista de strings.
# Usa la función map().
# ==============================================================================

def tupla_a_texto(tupla):
    """Une los elementos de una tupla en un solo texto separado por espacios.

    Args:
        tupla (tuple): La tupla que se quiere convertir.

    Returns:
        str: Los elementos de la tupla unidos en un texto.
    """
    texto = ""
    for elemento in tupla:
        # str() convierte cualquier valor (por ejemplo un número) en texto
        texto = texto + str(elemento) + " "
    # strip() quita el espacio que sobra al final
    return texto.strip()


def tuplas_a_strings(lista_tuplas):
    """Convierte una lista de tuplas en una lista de textos usando map().

    Args:
        lista_tuplas (list): Lista de tuplas.

    Returns:
        list: Lista de textos, uno por cada tupla.
    """
    return list(map(tupla_a_texto, lista_tuplas))


# Prueba
lista_tuplas = [("hola", "mundo"), ("python", "es", "genial"), (1, 2, 3)]
print(tuplas_a_strings(lista_tuplas))



# ==============================================================================
# Ejercicio 8
# Escribe un programa que pida al usuario dos números e intente dividirlos. Si
# el usuario ingresa un valor no numérico o intenta dividir por cero, maneja
# esas excepciones de manera adecuada. Asegúrate de mostrar un mensaje
# indicando si la división fue exitosa o no.
# ==============================================================================

try:
    # float() convierte el texto que escribe el usuario en número decimal
    numero1 = float(input("Introduce el primer número: "))
    numero2 = float(input("Introduce el segundo número: "))
    resultado = numero1 / numero2
    print("La división ha sido exitosa. Resultado:", resultado)
except ValueError:
    # Salta si el usuario escribe algo que no es un número, por ejemplo "hola"
    print("La división no se ha podido hacer: tienes que escribir números.")
except ZeroDivisionError:
    # Salta si el segundo número es 0
    print("La división no se ha podido hacer: no se puede dividir entre cero.")



# ==============================================================================
# Ejercicio 9
# Escribe una función que tome una lista de nombres de mascotas como parámetro
# y devuelva una nueva lista excluyendo ciertas mascotas prohibidas en España.
# La lista de mascotas a excluir es ["Mapache", "Tigre", "Serpiente Pitón",
# "Cocodrilo", "Oso"]. Usa la función filter().
# ==============================================================================

MASCOTAS_PROHIBIDAS = ["Mapache", "Tigre", "Serpiente Pitón", "Cocodrilo", "Oso"]


def esta_permitida(mascota):
    """Comprueba si una mascota no está en la lista de prohibidas.

    Args:
        mascota (str): Nombre de la mascota.

    Returns:
        bool: True si está permitida, False si está prohibida.
    """
    # Devuelve True si la mascota NO está en la lista de prohibidas
    return mascota not in MASCOTAS_PROHIBIDAS


def filtrar_mascotas(mascotas):
    """Quita de una lista las mascotas prohibidas en España usando filter().

    Args:
        mascotas (list): Lista de nombres de mascotas.

    Returns:
        list: Lista solo con las mascotas permitidas.
    """
    # filter() se queda solo con los elementos en los que esta_permitida devuelve True
    return list(filter(esta_permitida, mascotas))


# Prueba
mis_mascotas = ["Perro", "Gato", "Tigre", "Loro", "Oso", "Hámster"]
print(filtrar_mascotas(mis_mascotas))



# ==============================================================================
# Ejercicio 10
# Escribe una función que reciba una lista de números y calcule su promedio.
# Si la lista está vacía, lanza una excepción personalizada y maneja el error
# adecuadamente.
# ==============================================================================

# Excepción personalizada: es una clase que hereda de Exception
class ListaVaciaError(Exception):
    """Excepción personalizada que se lanza cuando una lista está vacía."""
    pass


def calcular_promedio(numeros):
    """Calcula el promedio de una lista de números.

    Args:
        numeros (list): Lista de números.

    Returns:
        float: El promedio de los números.

    Raises:
        ListaVaciaError: Si la lista está vacía.
    """
    if len(numeros) == 0:
        # raise lanza el error a propósito
        raise ListaVaciaError("La lista está vacía, no se puede calcular el promedio.")
    return sum(numeros) / len(numeros)


# Pruebas: una lista con números y otra vacía
for lista in [[4, 6, 8], []]:
    try:
        print("Promedio de", lista, "=", calcular_promedio(lista))
    except ListaVaciaError as error:
        print("Error:", error)



# ==============================================================================
# Ejercicio 11
# Escribe un programa que pida al usuario que introduzca su edad. Si el
# usuario ingresa un valor no numérico o un valor fuera del rango esperado
# (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones
# adecuadamente.
# ==============================================================================

class EdadFueraDeRangoError(Exception):
    """Excepción personalizada que se lanza cuando la edad no está entre 0 y 120."""
    pass


try:
    edad = int(input("Introduce tu edad: "))
    if edad < 0 or edad > 120:
        raise EdadFueraDeRangoError("La edad tiene que estar entre 0 y 120.")
    print("Tu edad es", edad, "años.")
except ValueError:
    print("Error: tienes que escribir un número entero, por ejemplo 25.")
except EdadFueraDeRangoError as error:
    print("Error:", error)



# ==============================================================================
# Ejercicio 12
# Genera una función que al recibir una frase devuelva una lista con la
# longitud de cada palabra. Usa la función map().
# ==============================================================================

def longitud_palabras(frase):
    """Calcula la longitud de cada palabra de una frase usando map().

    Args:
        frase (str): La frase que se quiere analizar.

    Returns:
        list: Lista con el número de letras de cada palabra.
    """
    # split() separa la frase en palabras usando los espacios
    palabras = frase.split()
    # len es una función incorporada, así que se la puedo pasar directamente a map
    return list(map(len, palabras))


# Prueba
print(longitud_palabras("Me gusta mucho programar en Python"))



# ==============================================================================
# Ejercicio 13
# Genera una función la cual, para un conjunto de caracteres, devuelva una
# lista de tuplas con cada letra en mayúsculas y minúsculas. Las letras no
# pueden estar repetidas. Usa la función map().
# ==============================================================================

def crear_tupla(letra):
    """Crea una tupla con una letra en mayúscula y en minúscula.

    Args:
        letra (str): Una letra.

    Returns:
        tuple: La tupla (MAYÚSCULA, minúscula).
    """
    return (letra.upper(), letra.lower())


def letras_mayus_minus(caracteres):
    """Devuelve las letras de un texto, sin repetir, en mayúscula y minúscula usando map().

    Args:
        caracteres (str): Conjunto de caracteres.

    Returns:
        list: Lista de tuplas (MAYÚSCULA, minúscula) sin letras repetidas.
    """
    # Primero quito las repetidas. Paso todo a minúscula para que "a" y "A" cuenten como la misma letra
    sin_repetir = []
    for letra in caracteres:
        if letra.lower() not in sin_repetir:
            sin_repetir.append(letra.lower())

    return list(map(crear_tupla, sin_repetir))


# Prueba
print(letras_mayus_minus("dsDAfeGas"))



# ==============================================================================
# Ejercicio 14
# Crea una función que retorne las palabras de una lista de palabras que
# comience con una letra en específico. Usa la función filter().
# ==============================================================================

def palabras_que_empiezan_por(palabras, letra):
    """Devuelve las palabras que empiezan por una letra usando filter().

    Args:
        palabras (list): Lista de palabras.
        letra (str): Letra por la que tienen que empezar.

    Returns:
        list: Las palabras que empiezan por esa letra.
    """
    # lambda es una función pequeña sin nombre: recibe una palabra y devuelve True o False
    # startswith() comprueba si un texto empieza por otro
    return list(filter(lambda palabra: palabra.startswith(letra), palabras))


# Prueba
frutas = ["manzana", "melón", "pera", "mango", "kiwi"]
print(palabras_que_empiezan_por(frutas, "m"))



# ==============================================================================
# Ejercicio 15
# Crea una función lambda que sume 3 a cada número de una lista dada.
# ==============================================================================

sumar_tres = lambda numero: numero + 3

numeros = [1, 5, 10, 20]

# Aplico la lambda a cada número con map()
print(list(map(sumar_tres, numeros)))



# ==============================================================================
# Ejercicio 16
# Escribe una función que tome una cadena de texto y un número entero n como
# parámetros y devuelva una lista de todas las palabras que sean más largas
# que n. Usa la función filter().
# ==============================================================================

def palabras_largas(texto, n):
    """Devuelve las palabras de un texto que tienen más de n letras usando filter().

    Args:
        texto (str): El texto que se quiere analizar.
        n (int): Número mínimo de letras (las palabras tienen que superarlo).

    Returns:
        list: Las palabras con más de n letras.
    """
    palabras = texto.split()
    return list(filter(lambda palabra: len(palabra) > n, palabras))


# Prueba: palabras con más de 4 letras
print(palabras_largas("El curso de Python es muy entretenido", 4))



# ==============================================================================
# Ejercicio 17
# Crea una función que tome una lista de dígitos y devuelva el número
# correspondiente. Por ejemplo, [5,7,2] corresponde al número quinientos
# setenta y dos (572). Usa la función reduce().
# ==============================================================================

# reduce no viene "de serie": está importado al principio del archivo (módulo functools)


def digitos_a_numero(digitos):
    """Convierte una lista de dígitos en el número que forman usando reduce().

    Args:
        digitos (list): Lista de dígitos, por ejemplo [5, 7, 2].

    Returns:
        int: El número formado, por ejemplo 572.
    """
    # reduce va acumulando: 5 -> 5*10+7 = 57 -> 57*10+2 = 572
    return reduce(lambda acumulado, digito: acumulado * 10 + digito, digitos)


# Prueba
print(digitos_a_numero([5, 7, 2]))



# ==============================================================================
# Ejercicio 18
# Escribe un programa en Python que cree una lista de diccionarios que
# contenga información de estudiantes (nombre, edad, calificación) y use la
# función filter para extraer a los estudiantes con una calificación mayor o
# igual a 90. Usa la función filter().
# ==============================================================================

estudiantes = [
    {"nombre": "Ana", "edad": 21, "calificacion": 95},
    {"nombre": "Luis", "edad": 22, "calificacion": 78},
    {"nombre": "Marta", "edad": 20, "calificacion": 90},
    {"nombre": "Pedro", "edad": 23, "calificacion": 85},
]

# Me quedo con los estudiantes cuya calificación sea >= 90
mejores = list(filter(lambda estudiante: estudiante["calificacion"] >= 90, estudiantes))

for estudiante in mejores:
    print(estudiante["nombre"], "-", estudiante["calificacion"])



# ==============================================================================
# Ejercicio 19
# Crea una función lambda que filtre los números impares de una lista dada.
# ==============================================================================

# Un número es impar si al dividirlo entre 2 el resto (%) no es 0
es_impar = lambda numero: numero % 2 != 0

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(list(filter(es_impar, numeros)))



# ==============================================================================
# Ejercicio 20
# Para una lista con elementos tipo integer y string obtén una nueva lista
# sólo con los valores int. Usa la función filter().
# ==============================================================================

mezcla = [1, "hola", 25, "python", 7, "3", 100]

# type() dice de qué tipo es un valor. "3" es un string, no un int
solo_enteros = list(filter(lambda elemento: type(elemento) == int, mezcla))

print(solo_enteros)



# ==============================================================================
# Ejercicio 21
# Crea una función que calcule el cubo de un número dado mediante una función
# lambda.
# ==============================================================================

cubo = lambda numero: numero ** 3   # ** es "elevado a"

print(cubo(3))  # 3 * 3 * 3 = 27



# ==============================================================================
# Ejercicio 22
# Dada una lista numérica, obtén el producto total de los valores de dicha
# lista. Usa la función reduce().
# ==============================================================================

numeros = [2, 3, 4, 5]

# 2*3 = 6 -> 6*4 = 24 -> 24*5 = 120
producto = reduce(lambda a, b: a * b, numeros)

print(producto)



# ==============================================================================
# Ejercicio 23
# Concatena una lista de palabras. Usa la función reduce().
# ==============================================================================

palabras = ["Python", "es", "muy", "útil"]

# Uno las palabras de dos en dos, dejando un espacio entre ellas
frase = reduce(lambda a, b: a + " " + b, palabras)

print(frase)



# ==============================================================================
# Ejercicio 24
# Calcula la diferencia total en los valores de una lista. Usa la función
# reduce().
# ==============================================================================

numeros = [100, 20, 10, 5]

# 100-20 = 80 -> 80-10 = 70 -> 70-5 = 65
diferencia = reduce(lambda a, b: a - b, numeros)

print(diferencia)



# ==============================================================================
# Ejercicio 25
# Crea una función que cuente el número de caracteres en una cadena de texto
# dada.
# ==============================================================================

def contar_caracteres(texto):
    """Cuenta los caracteres de un texto, incluidos los espacios.

    Args:
        texto (str): El texto que se quiere medir.

    Returns:
        int: Número de caracteres.
    """
    # len() cuenta todos los caracteres, incluidos los espacios
    return len(texto)


print(contar_caracteres("Hola mundo"))  # 10 (9 letras + 1 espacio)



# ==============================================================================
# Ejercicio 26
# Crea una función lambda que calcule el resto de la división entre dos
# números dados.
# ==============================================================================

resto = lambda a, b: a % b   # % calcula el resto de la división

print(resto(10, 3))  # 10 / 3 = 3 y sobra 1



# ==============================================================================
# Ejercicio 27
# Crea una función que calcule el promedio de una lista de números.
# ==============================================================================

def promedio(numeros):
    """Calcula el promedio de una lista de números.

    Args:
        numeros (list): Lista de números.

    Returns:
        float: El promedio, o 0 si la lista está vacía.
    """
    if len(numeros) == 0:
        return 0  # evito dividir entre cero si la lista está vacía
    return sum(numeros) / len(numeros)


print(promedio([2, 4, 6, 8]))



# ==============================================================================
# Ejercicio 28
# Crea una función que busque y devuelva el primer elemento duplicado en una
# lista dada.
# ==============================================================================

def primer_duplicado(lista):
    """Busca el primer elemento que aparece repetido en una lista.

    Args:
        lista (list): La lista donde buscar.

    Returns:
        El primer elemento duplicado, o None si no hay ninguno.
    """
    vistos = []  # aquí guardo los elementos que ya he visto
    for elemento in lista:
        if elemento in vistos:
            # Si ya lo había visto, es el primer duplicado
            return elemento
        vistos.append(elemento)
    return None  # None significa "no hay ninguno"


print(primer_duplicado([3, 5, 1, 5, 3]))  # 5
print(primer_duplicado([1, 2, 3]))        # None



# ==============================================================================
# Ejercicio 29
# Crea una función que convierta una variable en una cadena de texto y
# enmascare todos los caracteres con el carácter '#', excepto los últimos
# cuatro.
# ==============================================================================

def enmascarar(variable):
    """Convierte una variable en texto y tapa con '#' todo menos los 4 últimos caracteres.

    Args:
        variable: Cualquier valor (número, texto...).

    Returns:
        str: El texto enmascarado.
    """
    texto = str(variable)                 # paso la variable a texto
    ocultos = len(texto) - 4              # cuántos caracteres tengo que tapar
    return "#" * ocultos + texto[-4:]     # texto[-4:] son los 4 últimos


print(enmascarar(1234567890123456))
print(enmascarar("contraseña"))



# ==============================================================================
# Ejercicio 30
# Crea una función que determine si dos palabras son anagramas, es decir, si
# están formadas por las mismas letras pero en diferente orden.
# ==============================================================================

def son_anagramas(palabra1, palabra2):
    """Comprueba si dos palabras son anagramas (mismas letras en distinto orden).

    Args:
        palabra1 (str): Primera palabra.
        palabra2 (str): Segunda palabra.

    Returns:
        bool: True si son anagramas, False si no.
    """
    # sorted() ordena las letras alfabéticamente. Si quedan iguales, son anagramas
    return sorted(palabra1.lower()) == sorted(palabra2.lower())


print(son_anagramas("Roma", "amor"))   # True
print(son_anagramas("hola", "adiós"))  # False



# ==============================================================================
# Ejercicio 31
# Crea una función que solicite al usuario ingresar una lista de nombres y
# luego solicite un nombre para buscar en esa lista. Si el nombre está en la
# lista, se imprime un mensaje indicando que fue encontrado, de lo contrario,
# se lanza una excepción.
# ==============================================================================

def buscar_nombre():
    """Pide al usuario una lista de nombres y un nombre a buscar en ella.

    Raises:
        ValueError: Si el nombre buscado no está en la lista.
    """
    texto = input("Escribe varios nombres separados por comas: ")

    # split(",") separa por comas y strip() quita los espacios sobrantes
    nombres = []
    for nombre in texto.split(","):
        nombres.append(nombre.strip())

    buscado = input("¿Qué nombre quieres buscar? ").strip()

    if buscado in nombres:
        print("El nombre", buscado, "ha sido encontrado.")
    else:
        raise ValueError("El nombre " + buscado + " no está en la lista.")


try:
    buscar_nombre()
except ValueError as error:
    print("Error:", error)



# ==============================================================================
# Ejercicio 32
# Crea una función que tome un nombre completo y una lista de empleados,
# busque el nombre completo en la lista y devuelve el puesto del empleado si
# está en la lista, de lo contrario, devuelve un mensaje indicando que la
# persona no trabaja aquí.
# ==============================================================================

empleados = [
    {"nombre": "Laura Gómez", "puesto": "Analista de datos"},
    {"nombre": "Carlos Ruiz", "puesto": "Jefe de proyecto"},
    {"nombre": "Elena Martín", "puesto": "Desarrolladora"},
]


def buscar_puesto(nombre_completo, empleados):
    """Busca el puesto de un empleado por su nombre completo.

    Args:
        nombre_completo (str): Nombre y apellido de la persona.
        empleados (list): Lista de diccionarios con las claves "nombre" y "puesto".

    Returns:
        str: El puesto del empleado o un mensaje diciendo que no trabaja aquí.
    """
    for empleado in empleados:
        if empleado["nombre"] == nombre_completo:
            return empleado["puesto"]
    # Si termina el bucle sin encontrarlo
    return nombre_completo + " no trabaja aquí."


print(buscar_puesto("Carlos Ruiz", empleados))
print(buscar_puesto("Pepe Pérez", empleados))



# ==============================================================================
# Ejercicio 33
# Crea una función lambda que sume elementos correspondientes de dos listas
# dadas.
# ==============================================================================

sumar = lambda a, b: a + b

lista1 = [1, 2, 3]
lista2 = [10, 20, 30]

# map coge un elemento de cada lista: 1+10, 2+20, 3+30
print(list(map(sumar, lista1, lista2)))



# ==============================================================================
# Ejercicio 34
# Crea la clase Arbol, define un árbol genérico con un tronco y ramas como
# atributos. Los métodos disponibles son: crecer_tronco, nueva_rama,
# crecer_ramas, quitar_rama e info_arbol.
#
# Código a seguir:
# 1. Inicializar un árbol con un tronco de longitud 1 y una lista vacía de
#      ramas.
# 2. crecer_tronco: aumentar la longitud del tronco en una unidad.
# 3. nueva_rama: agregar una nueva rama de longitud 1 a la lista de ramas.
# 4. crecer_ramas: aumentar en una unidad la longitud de todas las ramas
#      existentes.
# 5. quitar_rama: eliminar una rama en una posición específica.
# 6. info_arbol: devolver información sobre la longitud del tronco, el número
#      de ramas y las longitudes de las mismas.
#
# Caso de uso: crear un árbol, crecer el tronco, añadir una rama, crecer las
# ramas, añadir dos ramas, retirar la rama de la posición 2 y obtener la
# información.
# ==============================================================================

class Arbol:
    """Clase que representa un árbol con un tronco y una lista de ramas."""
    def __init__(self):
        """Constructor de la clase Arbol: tronco de longitud 1 y sin ramas."""
        # __init__ se ejecuta al crear el árbol
        self.tronco = 1     # longitud del tronco
        self.ramas = []     # cada número de la lista es la longitud de una rama

    def crecer_tronco(self):
        """Aumenta en una unidad la longitud del tronco."""
        self.tronco = self.tronco + 1

    def nueva_rama(self):
        """Añade una nueva rama de longitud 1."""
        self.ramas.append(1)

    def crecer_ramas(self):
        """Aumenta en una unidad la longitud de todas las ramas."""
        # Recorro las posiciones de la lista y sumo 1 a cada rama
        for i in range(len(self.ramas)):
            self.ramas[i] = self.ramas[i] + 1

    def quitar_rama(self, posicion):
        """Elimina la rama que está en una posición concreta.

        Args:
            posicion (int): Posición de la rama en la lista (empieza en 0).
        """
        if 0 <= posicion < len(self.ramas):
            self.ramas.pop(posicion)   # pop() elimina el elemento de esa posición
        else:
            print("No existe ninguna rama en la posición", posicion)

    def info_arbol(self):
        """Devuelve la información del árbol.

        Returns:
            dict: Longitud del tronco, número de ramas y longitud de cada rama.
        """
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas,
        }


# Caso de uso
arbol = Arbol()            # 1. Crear un árbol
arbol.crecer_tronco()      # 2. Tronco: 1 -> 2
arbol.nueva_rama()         # 3. Ramas: [1]
arbol.crecer_ramas()       # 4. Ramas: [2]
arbol.nueva_rama()         # 5. Ramas: [2, 1]
arbol.nueva_rama()         #    Ramas: [2, 1, 1]
arbol.quitar_rama(2)       # 6. Quito la de la posición 2 -> [2, 1]
print(arbol.info_arbol())  # 7. Información



# ==============================================================================
# Ejercicio 36
# Crea la clase UsuarioBanco, representa a un usuario de un banco con su
# nombre, saldo y si tiene o no cuenta corriente. Proporciona métodos para
# realizar operaciones como retirar dinero, transferir dinero desde otro
# usuario y agregar dinero al saldo.
#
# Código a seguir:
# 1. Inicializar un usuario con su nombre, saldo y si tiene o no cuenta
#      corriente mediante True y False.
# 2. retirar_dinero: retirar dinero del saldo del usuario. Lanzará un error en
#      caso de no poder hacerse.
# 3. transferir_dinero: realizar una transferencia desde otro usuario al
#      usuario actual. Lanzará un error en caso de no poder hacerse.
# 4. agregar_dinero: agregar dinero al saldo del usuario.
#
# Caso de uso: crear "Alicia" (saldo 100) y "Bob" (saldo 50), ambos con cuenta
# corriente. Agregar 20 a Bob. Transferir 80 desde Bob a Alicia. Retirar 50 a
# Alicia.
# ==============================================================================

class UsuarioBanco:
    """Clase que representa a un usuario de un banco."""
    def __init__(self, nombre, saldo, cuenta_corriente):
        """Constructor de la clase UsuarioBanco.

        Args:
            nombre (str): Nombre del usuario.
            saldo (int o float): Dinero que tiene en la cuenta.
            cuenta_corriente (bool): True si tiene cuenta corriente, False si no.
        """
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente   # True o False

    def retirar_dinero(self, cantidad):
        """Retira dinero del saldo del usuario.

        Args:
            cantidad (int o float): Dinero que se quiere retirar.

        Raises:
            ValueError: Si no tiene cuenta corriente o no tiene saldo suficiente.
        """
        if not self.cuenta_corriente:
            raise ValueError(self.nombre + " no tiene cuenta corriente.")
        if cantidad > self.saldo:
            raise ValueError(self.nombre + " no tiene saldo suficiente para retirar " + str(cantidad) + ".")
        self.saldo = self.saldo - cantidad

    def transferir_dinero(self, otro_usuario, cantidad):
        """Transfiere dinero desde otro usuario a este usuario.

        Args:
            otro_usuario (UsuarioBanco): Usuario del que sale el dinero.
            cantidad (int o float): Dinero que se transfiere.

        Raises:
            ValueError: Si alguno no tiene cuenta corriente o el otro usuario no tiene saldo suficiente.
        """
        # El dinero sale de otro_usuario y entra en este usuario (self)
        if not self.cuenta_corriente or not otro_usuario.cuenta_corriente:
            raise ValueError("Los dos usuarios necesitan cuenta corriente para transferir.")
        if cantidad > otro_usuario.saldo:
            raise ValueError(otro_usuario.nombre + " no tiene saldo suficiente para transferir " + str(cantidad) + ".")
        otro_usuario.saldo = otro_usuario.saldo - cantidad
        self.saldo = self.saldo + cantidad

    def agregar_dinero(self, cantidad):
        """Suma dinero al saldo del usuario.

        Args:
            cantidad (int o float): Dinero que se añade.
        """
        self.saldo = self.saldo + cantidad


# Caso de uso
alicia = UsuarioBanco("Alicia", 100, True)
bob = UsuarioBanco("Bob", 50, True)

bob.agregar_dinero(20)
print("Bob tras ingresar 20:", bob.saldo)          # 70

try:
    alicia.transferir_dinero(bob, 80)              # Bob solo tiene 70: no puede
    print("Transferencia hecha.")
except ValueError as error:
    print("Error en la transferencia:", error)

try:
    alicia.retirar_dinero(50)
    print("Alicia tras retirar 50:", alicia.saldo)  # 50
except ValueError as error:
    print("Error al retirar:", error)

print("Saldo final -> Alicia:", alicia.saldo, "| Bob:", bob.saldo)



# ==============================================================================
# Ejercicio 37
# Crea una función llamada procesar_texto que procesa un texto según la opción
# especificada: contar_palabras, reemplazar_palabras, eliminar_palabra. Estas
# opciones son otras funciones que tenemos que definir primero y llamar dentro
# de la función procesar_texto.
#
# 1. contar_palabras: contar el número de veces que aparece cada palabra en el
#      texto. Devuelve un diccionario.
# 2. reemplazar_palabras: reemplazar una palabra_original del texto por una
#      palabra_nueva. Devuelve el texto con el reemplazo.
# 3. eliminar_palabra: eliminar una palabra del texto. Devuelve el texto con
#      la palabra eliminada.
# 4. procesar_texto: toma un texto, una opción ("contar", "reemplazar",
#      "eliminar") y un número de argumentos variable según la opción.
#
# Caso de uso: comprueba el funcionamiento completo de procesar_texto.
# ==============================================================================

def contar_palabras(texto):
    """Cuenta cuántas veces aparece cada palabra en un texto.

    Args:
        texto (str): El texto que se quiere analizar.

    Returns:
        dict: Cada palabra con su número de apariciones.
    """
    contador = {}
    for palabra in texto.split():
        if palabra in contador:
            contador[palabra] = contador[palabra] + 1
        else:
            contador[palabra] = 1
    return contador


def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    """Cambia una palabra del texto por otra.

    Args:
        texto (str): El texto original.
        palabra_original (str): La palabra que se quiere cambiar.
        palabra_nueva (str): La palabra que se pone en su lugar.

    Returns:
        str: El texto con el reemplazo hecho.
    """
    # Lo hago palabra por palabra para no cambiar trozos de otras palabras
    nuevas = []
    for palabra in texto.split():
        if palabra == palabra_original:
            nuevas.append(palabra_nueva)
        else:
            nuevas.append(palabra)
    return " ".join(nuevas)   # join() vuelve a unir la lista en un texto


def eliminar_palabra(texto, palabra_a_eliminar):
    """Elimina una palabra del texto.

    Args:
        texto (str): El texto original.
        palabra_a_eliminar (str): La palabra que se quiere quitar.

    Returns:
        str: El texto sin esa palabra.
    """
    nuevas = []
    for palabra in texto.split():
        if palabra != palabra_a_eliminar:
            nuevas.append(palabra)
    return " ".join(nuevas)


def procesar_texto(texto, opcion, *args):
    """Procesa un texto según la opción elegida.

    Args:
        texto (str): El texto que se quiere procesar.
        opcion (str): "contar", "reemplazar" o "eliminar".
        *args: Argumentos extra que necesita cada opción
            (reemplazar: palabra_original, palabra_nueva; eliminar: palabra).

    Returns:
        dict o str: El resultado de la opción elegida o un mensaje de error.
    """
    # *args recoge todos los argumentos extra en una tupla
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        return eliminar_palabra(texto, args[0])
    else:
        return "Opción no válida. Usa 'contar', 'reemplazar' o 'eliminar'."


# Caso de uso
texto = "el perro come y el gato duerme y el perro juega"
print(procesar_texto(texto, "contar"))
print(procesar_texto(texto, "reemplazar", "perro", "loro"))
print(procesar_texto(texto, "eliminar", "el"))
print(procesar_texto(texto, "bailar"))



# ==============================================================================
# Ejercicio 38
# Genera un programa que nos diga si es de noche, de día o tarde según la hora
# proporcionada por el usuario.
# ==============================================================================

# Criterio que uso: día de 6 a 13 h, tarde de 14 a 20 h, noche de 21 a 5 h
try:
    hora = int(input("¿Qué hora es? (número entero de 0 a 23): "))
    if hora < 0 or hora > 23:
        print("Esa hora no existe. Escribe un número de 0 a 23.")
    elif hora >= 6 and hora <= 13:
        print("Es de día.")
    elif hora >= 14 and hora <= 20:
        print("Es de tarde.")
    else:
        print("Es de noche.")
except ValueError:
    print("Error: tienes que escribir un número entero.")



# ==============================================================================
# Ejercicio 39
# Escribe un programa que determine qué calificación en texto tiene un alumno
# en base a su calificación numérica. Las reglas de calificación son:
# - 0 - 69 insuficiente
# - 70 - 79 bien
# - 80 - 89 muy bien
# - 90 - 100 excelente
# ==============================================================================

try:
    nota = float(input("Introduce la calificación (0-100): "))
    if nota < 0 or nota > 100:
        print("La calificación tiene que estar entre 0 y 100.")
    elif nota < 70:
        print("Insuficiente")
    elif nota < 80:
        print("Bien")
    elif nota < 90:
        print("Muy bien")
    else:
        print("Excelente")
except ValueError:
    print("Error: tienes que escribir un número.")



# ==============================================================================
# Ejercicio 40
# Escribe una función que tome dos parámetros: figura (una cadena que puede
# ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con los datos
# necesarios para calcular el área de la figura).
# ==============================================================================

def calcular_area(figura, datos):
    """Calcula el área de un rectángulo, un círculo o un triángulo.

    Args:
        figura (str): "rectangulo", "circulo" o "triangulo".
        datos (tuple): (base, altura) para rectángulo y triángulo; (radio,) para círculo.

    Returns:
        float o str: El área de la figura, o un mensaje si la figura no es válida.
    """
    if figura == "rectangulo":
        base, altura = datos          # desempaqueto la tupla en dos variables
        return base * altura
    elif figura == "circulo":
        radio = datos[0]
        return math.pi * radio ** 2
    elif figura == "triangulo":
        base, altura = datos
        return base * altura / 2
    else:
        return "Figura no válida"


print(calcular_area("rectangulo", (4, 5)))          # 20
print(round(calcular_area("circulo", (3,)), 2))     # 28.27 -> (3,) es una tupla de un elemento
print(calcular_area("triangulo", (6, 4)))           # 12.0
print(calcular_area("hexagono", (2,)))



# ==============================================================================
# Ejercicio 41
# Programa que utilice condicionales para determinar el monto final de una
# compra en una tienda en línea, después de aplicar un descuento:
# 1. Solicita al usuario que ingrese el precio original de un artículo.
# 2. Pregunta al usuario si tiene un cupón de descuento (respuesta sí o no).
# 3. Si el usuario responde que sí, solicita que ingrese el valor del cupón de
#      descuento.
# 4. Aplica el descuento al precio original del artículo, siempre y cuando el
#      valor del cupón sea válido (es decir, mayor a cero). Por ejemplo,
#      descuento de 15€.
# 5. Muestra el precio final de la compra, teniendo en cuenta el descuento
#      aplicado o sin él.
# 6. Utiliza estructuras de control de flujo como if, elif y else.
# ==============================================================================

try:
    precio = float(input("Precio original del artículo (€): "))
    respuesta = input("¿Tienes un cupón de descuento? (sí/no): ").strip().lower()

    if respuesta == "sí" or respuesta == "si":
        cupon = float(input("Valor del cupón (€): "))
        if cupon <= 0:
            print("El cupón no es válido. No se aplica descuento.")
            precio_final = precio
        elif cupon >= precio:
            print("El cupón cubre todo el precio.")
            precio_final = 0
        else:
            precio_final = precio - cupon
    elif respuesta == "no":
        precio_final = precio
    else:
        print("Respuesta no reconocida. No se aplica descuento.")
        precio_final = precio

    print("Precio final de la compra:", round(precio_final, 2), "€")
except ValueError:
    print("Error: el precio y el cupón tienen que ser números.")

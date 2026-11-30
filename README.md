# PYTHON_KATAS
# Proyecto Lógica: Katas de Python


## Contenido del repositorio


| `katas_python.py` | Los 40 ejercicios resueltos. Cada uno va encabezado por un comentario con su enunciado |
| `README.md` | Este archivo: pasos seguidos y cómo ejecutar el proyecto |



## Cómo ejecutarlo

1. Tener instalado Python 3 
2. Abrir la carpeta en Visual Studio Code.
3. Ejecutar `katas_python.py` con el botón ▶ o desde la terminal:



Los ejercicios 8, 11, 31, 38, 39 y 41 piden datos por teclado (`input()`), así que el programa se para y espera a que escribas en la terminal.

## Pasos seguidos durante el proyecto

1. Leer el enunciado y agrupar los ejercicios por tema.
2. Preparar el archivo. Un único `.py`, con los `import` al principio y una sola vez (`math` y `reduce` de `functools`), como se explica en la unidad de librerías.
3. Resolver cada ejercicio con la misma estructura:
   - comentario con el enunciado,
   - función con un nombre descriptivo y su docstring (qué hace, `Args`, `Returns`),
   - comentarios en los pasos que más me costaron,
   - una prueba con `print()` para comprobar el resultado.
4. Usar la herramienta que pide cada enunciado. Cuando el enunciado dice `map()`, `filter()`, `reduce()` o `lambda`, la solución usa exactamente esas funciones.
5. Programación orientada a objetos. En las clases `Arbol` y `UsuarioBanco` definí el método constructor `__init__`, los atributos con `self` y un método por cada acción del enunciado. Después ejecuté el caso de uso que pide el enunciado.
7. Probar todo. Ejecuté el archivo entero con distintos datos de entrada, también con datos incorrectos, para comprobar que cada ejercicio da el resultado esperado.

## Decisiones donde el enunciado no lo concreta

- **Ejercicio 13:** "a" y "A" cuentan como la misma letra, así que no se repiten.
- **Ejercicio 19:** "filtrar los impares" se interpreta como quedarse con los impares.
- **Ejercicio 23:** las palabras se concatenan separadas por un espacio. 
- **Ejercicio 38:** día de 6 a 13 h, tarde de 14 a 20 h y noche de 21 a 5 h.
- **Ejercicio 41:** si el cupón es mayor que el precio, el precio final es 0 (nunca negativo).

## Conocimientos que demuestra

- Tipos de datos básicos y funciones incorporadas
- Estructuras de datos (listas, tuplas, diccionarios) y sus métodos
- Condicionales (`if / elif / else`, anidados, `and` / `or`)
- Estructuras de iteración (`for`, `range`)
- Funciones: parámetros por defecto, `*args`, recursividad, `lambda`, `map`, `filter`, `reduce`
- Clases y programación orientada a objetos
- Módulos (`math`, `functools`)
- Buenas prácticas: nombres descriptivos, docstrings, comentarios y manejo de errores

  Autor: Alba Gil

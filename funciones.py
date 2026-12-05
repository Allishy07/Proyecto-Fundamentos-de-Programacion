"""
Modulo de funciones auxiliares para el Gestor de Rutinas.

Contiene funciones de validacion de entradas numericas, limpieza de
cadenas de texto, calculos de entrenamiento (volumen total, 1RM y
repeticiones totales) y persistencia de datos en archivos de texto.

Referencias al API oficial de Python (Python 3):
- Lectura y escritura de archivos (open, file.write):
  https://docs.python.org/3/tutorial/inputoutput.html
- Metodos de cadenas (str.strip, str.split, str.title):
  https://docs.python.org/3/library/stdtypes.html#string-methods
"""


def pedir_positivo(mensaje):
    """Solicita un numero positivo al usuario y valida la entrada."""
    valor = float(input(mensaje))
    while valor <= 0:
        print("Error: ingresa un numero mayor a cero.")
        valor = float(input(mensaje))
    return valor


def limpiar_nombre_ejercicio(nombre_crudo):
    """Elimina espacios extra y formatea el nombre en tipo titulo."""
    return nombre_crudo.strip().title()


def volumen_total(p_ejercicio, num_series, num_rep):
    """Calcula el volumen total (peso por series por repeticiones)."""
    return p_ejercicio * num_series * num_rep


def repeticion_max(num_rep, p_ejercicio):
    """Estima la repeticion maxima (1RM) con base en repeticiones."""
    return ((num_rep / 30) + 1) * p_ejercicio


def repeticiones_totales(num_series, num_rep):
    """Calcula el total de repeticiones (series por repeticiones)."""
    return num_series * num_rep


def guardar_rutina(rutina):
    """Guarda los ejercicios de una rutina al final de rutinas.txt."""
    with open("rutinas.txt", "a", encoding="utf-8") as file:
        for ejercicio in rutina:
            linea = (
                ejercicio[0] + "\t"
                + str(ejercicio[1]) + "\t"
                + str(ejercicio[2]) + "\t"
                + str(ejercicio[3]) + "\t"
                + str(ejercicio[4]) + "\n"
            )
            file.write(linea)


def ver_historial():
    """Lee e imprime todas las rutinas almacenadas en rutinas.txt."""
    with open("rutinas.txt", "a", encoding="utf-8") as file:
        pass
    contador = 0
    with open("rutinas.txt", "r", encoding="utf-8") as file:
        for linea in file:
            datos = linea.strip().split("\t")
            print(
                "Ejercicio:", datos[0],
                "| Peso:", datos[1],
                "| Series:", datos[2],
                "| Repeticiones:", datos[3],
                "| Volumen:", datos[4]
            )
            contador = contador + 1
    if contador == 0:
        print("Todavia no hay rutinas guardadas en el historial")

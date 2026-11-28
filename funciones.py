def limpiar_nombre_ejercicio(nombre):
    caracteres_validos = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ áéíóúÁÉÍÓÚñÑ"
    nombre_limpio = ""
    for caracter in nombre:
        if caracter in caracteres_validos:
            nombre_limpio += caracter
    return nombre_limpio.strip().title()

def pedir_positivo(mensaje):
    valor = float(input(mensaje))
    while valor <= 0:
        print("Error: El valor debe ser mayor a 0. Intenta de nuevo")
        valor = float(input(mensaje))
    return valor

def volumen_total(p_ejercicio, num_series, num_rep):
    return p_ejercicio * num_series * num_rep

def repeticion_max(num_rep, p_ejercicio):
    return ((num_rep / 30) + 1) * p_ejercicio

def repeticiones_totales(num_series, num_rep):
    return num_series * num_rep 

def guardar_rutina(rutina):
    with open("rutinas.txt", "a", encoding = "utf-8") as file:
        for ejercicio in rutina:
            linea = ejercicio[0] + "\t" + str(ejercicio[1]) + "\t" + str(ejercicio[2]) + "\t" + str(ejercicio[3]) + "\t" + str(ejercicio[4]) + "\n"
            file.write(linea)

def ver_historial():
    with open("rutinas.txt", "a", encoding="utf-8") as file:
        pass
    contador = 0
    with open("rutinas.txt", "r", encoding ="utf-8") as file:
        for linea in file: 
            datos = linea.strip().split("\t")
            
            print("Ejercicio:" , datos[0], "| Peso:" , datos[1], "| Series:" , datos[2], "| Repeticiones:" , datos[3],"| Volumen:" , datos[4])
            contador = contador + 1
    if contador == 0:
        print("Todavia no hay rutinas guardadas en el historial")
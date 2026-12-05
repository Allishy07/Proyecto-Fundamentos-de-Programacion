"""
Gestor de Rutinas de Entrenamiento en Gimnasio.

Planteamiento del problema:
Este programa resuelve la necesidad de registrar, calcular y dar
seguimiento al volumen de entrenamiento, repeticiones totales y
repeticion maxima (1RM) en sesiones de gimnasio, permitiendo convertir
unidades de peso (lb a kg), editar registros previos y almacenar un
historial persistente en archivos de texto.

Referencias al API oficial de Python (Python 3):
- Funciones integradas (open, input, print, len, int, float, str):
  https://docs.python.org/3/library/functions.html
- Metodos de cadenas (str.strip, str.lower, str.split, str.title):
  https://docs.python.org/3/library/stdtypes.html#string-methods
"""

import funciones as fn

FACTOR_LB_A_KG = 0.453592


def main():
    """Ejecuta el ciclo principal del menu del gestor de rutinas."""
    rutina_actual = []
    opcion = 0

    while opcion != 8:
        print("\nGESTOR DE RUTINAS")
        print("1. Agregar Ejercicio")
        print("2. Calcular 1RM")
        print("3. Calcular Repeticiones Totales")
        print("4. Ver mi rutina de hoy")
        print("5. Editar un ejercicio")
        print("6. Guardar archivo")
        print("7. Ver el historial de rutinas")
        print("8. Salir")

        opcion = int(fn.pedir_positivo("Elige una opcion (1-8): "))

        # Opcion 1: Registrar un nuevo ejercicio en la sesion actual
        if opcion == 1:
            nombre_crudo = input("Nombre del ejercicio: ")
            nombre = fn.limpiar_nombre_ejercicio(nombre_crudo)

            p_ejercicio = fn.pedir_positivo("Ingresa peso del ejercicio: ")

            unidad = input("El peso es en 'kg' o 'lb'?: ").strip().lower()

            if unidad == "lb":
                peso_en_kg = p_ejercicio * FACTOR_LB_A_KG
            else:
                peso_en_kg = p_ejercicio
                unidad = "kg"

            num_series = int(
                fn.pedir_positivo(
                    "Ingresa el numero de series del ejercicio: "
                )
            )
            num_rep = int(
                fn.pedir_positivo("Ingresa el numero de repeticiones: ")
            )

            volumen = fn.volumen_total(peso_en_kg, num_series, num_rep)
            print("El volumen total del ejercicio fue de", volumen)

            ejercicio = [nombre, peso_en_kg, num_series, num_rep, volumen]
            rutina_actual.append(ejercicio)

        # Opcion 2: Calcular 1RM (Repeticion Maxima estimada)
        elif opcion == 2:
            num_rep = int(
                fn.pedir_positivo("Ingresa el numero de repeticiones: ")
            )
            p_ejercicio = fn.pedir_positivo("Ingresa peso del ejercicio: ")
            print("El 1RM es de", fn.repeticion_max(num_rep, p_ejercicio))

        # Opcion 3: Calcular repeticiones totales de un ejercicio
        elif opcion == 3:
            num_series = int(
                fn.pedir_positivo(
                    "Ingresa el numero de series del ejercicio: "
                )
            )
            num_rep = int(
                fn.pedir_positivo("Ingresa el numero de repeticiones: ")
            )
            print(
                "El numero de repeticiones totales es de",
                fn.repeticiones_totales(num_series, num_rep)
            )

        # Opcion 4: Mostrar ejercicios agregados en la sesion actual
        elif opcion == 4:
            if len(rutina_actual) == 0:
                print("Todavia no has agregado ningun ejercicio")
            else:
                for i in range(len(rutina_actual)):
                    print(i, rutina_actual[i])

        # Opcion 5: Editar un ejercicio guardado en rutinas.txt
        elif opcion == 5:
            rutina_guardada = []
            with open("rutinas.txt", "a", encoding="utf-8") as file:
                pass
            with open("rutinas.txt", "r", encoding="utf-8") as file:
                for linea in file:
                    datos = linea.strip().split("\t")
                    datos = [
                        datos[0],
                        float(datos[1]),
                        int(datos[2]),
                        int(datos[3]),
                        float(datos[4])
                    ]
                    rutina_guardada.append(datos)

            if len(rutina_guardada) == 0:
                print("No hay ejercicios para editar")
            else:
                for i in range(len(rutina_guardada)):
                    print(i, rutina_guardada[i][0])

                fila = int(
                    input("Ingresa el numero del ejercicio a editar: ")
                )

                if fila < len(rutina_guardada) and fila >= 0:
                    print("1. Peso")
                    print("2. Series")
                    print("3. Repeticiones")
                    columna = int(
                        fn.pedir_positivo(
                            "Que dato quieres editar? (1-3): "
                        )
                    )

                    if columna in [1, 2, 3]:
                        nuevo_valor = fn.pedir_positivo(
                            "Ingresa el nuevo valor: "
                        )
                        if columna in [2, 3]:
                            nuevo_valor = int(nuevo_valor)
                        rutina_guardada[fila][columna] = nuevo_valor
                        nuevo_peso = rutina_guardada[fila][1]
                        nuevas_series = rutina_guardada[fila][2]
                        nuevas_reps = rutina_guardada[fila][3]

                        rutina_guardada[fila][4] = fn.volumen_total(
                            nuevo_peso, nuevas_series, nuevas_reps
                        )
                        print("Ejercicio actualizado correctamente")
                        with open(
                            "rutinas.txt", "w", encoding="utf-8"
                        ) as file:
                            for ejercicio in rutina_guardada:
                                linea = (
                                    ejercicio[0] + "\t"
                                    + str(ejercicio[1]) + "\t"
                                    + str(ejercicio[2]) + "\t"
                                    + str(ejercicio[3]) + "\t"
                                    + str(ejercicio[4]) + "\n"
                                )
                                file.write(linea)
                    else:
                        print("Opcion no valida")
                else:
                    print("Numero de ejercicio no valido")

        # Opcion 6: Guardar la rutina actual en rutinas.txt
        elif opcion == 6:
            if len(rutina_actual) == 0:
                print("Todavia no has agregado ningun ejercicio")
            else:
                fn.guardar_rutina(rutina_actual)
                rutina_actual = []
                print("Guardado correctamente")

        # Opcion 7: Leer y mostrar el historial en rutinas.txt
        elif opcion == 7:
            fn.ver_historial()

        # Opcion 8: Finalizar la ejecucion del programa
        elif opcion == 8:
            print("Saliendo")

        else:
            print("Entrada no valida")


if __name__ == "__main__":
    main()



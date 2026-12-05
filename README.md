# Proyecto-Fundamentos-de-Programacion

## Gestor de rutinas de entrenamiento y cargas de entrenamiento

### Contexto

Para el desarrollo de fuerza y el entrenamiento basado en la hipertrofia es imprescindible llevar un registro riguroso con el objetivo de realizar una sobrecarga progresiva. Esto para que los músculos crezcan y se fortalezcan, es necesario que poco a poco someter a los músculos a estímulos mayores, ya sea incrementando el peso, las repeticiones o las series. También es esencial seguir un entrenamiento estructurado mediante "splits" para llevar una bitácora precisa. Registrar estos datos, además ayuda a planificar sesiones futuras para asegurar una mejora continua y evitar el estancamiento.

En este proyecto se espera realizar un gestor de rutinas de levantamiento de pesas diseñado para registrar y analizar el progreso físico del usuario. Este proyecto resulta particularmente interesante porque transforma un registro manual a un modelo computacional estructurado, que se convierte en una utilidad genuina. Cualquier persona enfocada en el acondicionamiento físico puede integrarlo en su día a día para medir y optimizar su progresión real en el gimnasio.

## Algoritmo

### Entrada

* Opción del menú (1 a 8).
* Nombre del ejercicio.
* Peso del ejercicio y unidad (kg o lb).
* Número de series.
* Número de repeticiones.
* Número de ejercicio y nuevo valor (al editar en `rutinas.txt`).

### Proceso

Inicio

1. Llamar a la función principal `main()`.
2. Definir constante `FACTOR_LB_A_KG = 0.453592`.
3. Iniciar una lista vacía llamada `rutina_actual` y `opcion = 0`.
4. Mientras `opcion` sea diferente de 8:
   * Mostrar menú de opciones (1 a 8).
   * Leer y validar `opcion`.
   * Si `opcion` es igual a 1 (Agregar ejercicio):
     * Insertar y limpiar nombre del ejercicio.
     * Insertar peso del ejercicio y unidad (`kg` o `lb`).
     * Si la unidad es `lb`, convertir el peso a kilogramos multiplicando por `FACTOR_LB_A_KG`.
     * Insertar número de series y número de repeticiones.
     * Calcular volumen total del ejercicio.
     * Agrupar los datos (`nombre`, `peso_en_kg`, `num_series`, `num_rep`, `volumen`) y guardar en `rutina_actual`.
   * Si `opcion` es igual a 2 (Calcular 1RM):
     * Insertar número de repeticiones y peso del ejercicio.
     * Calcular y mostrar la repetición máxima (1RM).
   * Si `opcion` es igual a 3 (Calcular repeticiones totales):
     * Insertar número de series y número de repeticiones.
     * Calcular y mostrar el total de repeticiones.
   * Si `opcion` es igual a 4 (Ver mi rutina de hoy):
     * Si `rutina_actual` está vacía, mostrar aviso; si no, recorrer e imprimir cada ejercicio.
   * Si `opcion` es igual a 5 (Editar un ejercicio):
     * Leer los ejercicios guardados desde `rutinas.txt` en la matriz `rutina_guardada`.
     * Seleccionar el número de ejercicio y el dato a modificar (peso, series o repeticiones).
     * Actualizar el valor, recalcular el volumen total y sobrescribir `rutinas.txt` en modo escritura (`"w"`).
   * Si `opcion` es igual a 6 (Guardar archivo):
     * Guardar los ejercicios de `rutina_actual` al final de `rutinas.txt` en modo agregar (`"a"`) y vaciar `rutina_actual`.
   * Si `opcion` es igual a 7 (Ver el historial de rutinas):
     * Leer cada línea de `rutinas.txt` separada por tabuladores (`\t`) e imprimir el historial completo.
   * Si `opcion` es igual a 8 (Salir):
     * Mostrar mensaje de salida y terminar el ciclo.
5. Fin del ciclo.

Fin

### Salida

* Volumen total, repetición máxima (1RM) y repeticiones totales calculadas.
* Rutina actual en sesión e historial completo guardado en consola.
* Archivo `rutinas.txt` actualizado con los ejercicios registrados.

## Estructura del proyecto

* `proyecto_final.py`: Programa principal con función `main()`, constante `FACTOR_LB_A_KG` y menú de opciones.
* `funciones.py`: Biblioteca modular con funciones documentadas de validación, limpieza de cadenas, cálculos y manejo de archivos.
* `rutinas.txt`: Archivo de texto delimitado por tabuladores (`\t`) para almacenar el historial de rutinas.
* `correcciones.txt`: Solicitud de reevaluación de criterios en la hoja de competencias.

## Instrucciones de ejecución

1. Guardar `proyecto_final.py` y `funciones.py` en la misma carpeta.
2. Ejecutar en terminal: `python3 proyecto_final.py`

## Referencias al API de Python 3

* Manejo de archivos (`open`, `with`, `file.write`): https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
* Métodos de cadenas (`str.strip`, `str.lower`, `str.title`, `str.split`): https://docs.python.org/3/library/stdtypes.html#string-methods
* Funciones integradas (`input`, `print`, `int`, `float`, `str`, `len`, `range`): https://docs.python.org/3/library/functions.html

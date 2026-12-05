# Proyecto-Fundamentos-de-Programacion

## Gestor de rutinas de entrenamiento y cargas de entrenamiento

### Contexto

Para el desarrollo de fuerza y el entrenamiento basado en la hipertrofia es imprescindible llevar un registro riguroso con el objetivo de realizar una sobrecarga progresiva. Esto para que los músculos crezcan y se fortalezcan, es necesario que poco a poco someter a los músculos a estímulos mayores, ya sea incrementando el peso, las repeticiones o las series. También es esencial seguir un entrenamiento estructurado mediante "splits" para llevar una bitácora precisa. Registrar estos datos, además ayuda a planificar sesiones futuras para asegurar una mejora continua y evitar el estancamiento.

En este proyecto se espera realizar un gestor de rutinas de levantamiento de pesas diseñado para registrar y analizar el progreso físico del usuario. Este proyecto resulta particularmente interesante porque transforma un registro manual a un modelo computacional estructurado, que se convierte en una utilidad genuina. Cualquier persona enfocada en el acondicionamiento físico puede integrarlo en su día a día para medir y optimizar su progresión real en el gimnasio.

## Algoritmo

### Entrada

* `opcion` (int): numero entero del 1 al 8 para elegir una accion del menu.
* `nombre_crudo` (str): texto con el nombre del ejercicio.
* `p_ejercicio` (float): numero decimal con el peso levantado.
* `unidad` (str): texto para indicar si el peso es en kg o lb.
* `num_series` (int): numero entero con la cantidad de series.
* `num_rep` (int): numero entero con la cantidad de repeticiones.
* `fila` (int): numero entero con la posicion del ejercicio a editar.
* `columna` (int): numero entero del 1 al 3 para elegir peso, series o repeticiones.
* `nuevo_valor` (float o int): nuevo dato numerico para actualizar el ejercicio.

### Proceso

Inicio

1. Llamar a la funcion principal `main()`.
2. Definir la constante `FACTOR_LB_A_KG = 0.453592` (float).
3. Iniciar la lista vacia `rutina_actual = []` (list) y la variable `opcion = 0` (int).
4. Mientras `opcion` sea diferente de 8:
   - 4.1. Mostrar el menu de opciones del 1 al 8.
   - 4.2. Leer y validar `opcion` (int).
   - 4.3. Si `opcion` es igual a 1 (Agregar ejercicio):
     - 4.3.1. Leer `nombre_crudo` (str) y darle formato con `limpiar_nombre_ejercicio()`.
     - 4.3.2. Leer `p_ejercicio` (float) y `unidad` (str).
     - 4.3.3. Si `unidad` es igual a `"lb"`, multiplicar `p_ejercicio` por `FACTOR_LB_A_KG`; si no, conservar `p_ejercicio`.
     - 4.3.4. Leer `num_series` (int) y `num_rep` (int).
     - 4.3.5. Calcular `volumen` (float) con `volumen_total()`.
     - 4.3.6. Guardar los datos del ejercicio en una lista y agregarla a `rutina_actual`.
   - 4.4. Si `opcion` es igual a 2 (Calcular 1RM):
     - 4.4.1. Leer `num_rep` (int) y `p_ejercicio` (float).
     - 4.4.2. Calcular y mostrar la repeticion maxima (float) con `repeticion_max()`.
   - 4.5. Si `opcion` es igual a 3 (Calcular repeticiones totales):
     - 4.5.1. Leer `num_series` (int) y `num_rep` (int).
     - 4.5.2. Calcular y mostrar el total (int) con `repeticiones_totales()`.
   - 4.6. Si `opcion` es igual a 4 (Ver mi rutina de hoy):
     - 4.6.1. Si `rutina_actual` esta vacia, mostrar aviso; si no, recorrer e imprimir cada ejercicio.
   - 4.7. Si `opcion` es igual a 5 (Editar un ejercicio):
     - 4.7.1. Leer los datos de `rutinas.txt` y guardarlos en la matriz `rutina_guardada` (list).
     - 4.7.2. Si `rutina_guardada` esta vacia, mostrar aviso; si no, leer `fila` (int), `columna` (int) y `nuevo_valor` (float o int).
     - 4.7.3. Actualizar el dato, recalcular `volumen` (float) y sobrescribir `rutinas.txt` en modo escritura (`"w"`).
   - 4.8. Si `opcion` es igual a 6 (Guardar archivo):
     - 4.8.1. Si `rutina_actual` esta vacia, mostrar aviso; si no, guardar en `rutinas.txt` en modo agregar (`"a"`) y vaciar `rutina_actual`.
   - 4.9. Si `opcion` es igual a 7 (Ver el historial de rutinas):
     - 4.9.1. Leer cada linea de `rutinas.txt` separada por tabuladores e imprimir el historial.
   - 4.10. Si `opcion` es igual a 8 (Salir):
     - 4.10.1. Mostrar mensaje de salida y dejar `opcion` en 8.
   - 4.11. En otro caso:
     - 4.11.1. Mostrar mensaje de entrada no valida.
5. Fin del ciclo Mientras.

Fin

### Salida

* `volumen` (float): volumen total levantado por ejercicio.
* `1RM` (float): repeticion maxima estimada.
* `repeticiones_totales` (int): total de repeticiones por ejercicio.
* `rutina_actual` e historial (list / str): ejercicios mostrados en pantalla.
* `rutinas.txt`: archivo de texto con los registros guardados.

## Archivos del proyecto

* `proyecto_final.py`: programa principal con funcion `main()` y menu de opciones.
* `funciones.py`: funciones de validacion, limpieza de texto, calculos y manejo de archivos.
* `rutinas.txt`: archivo donde se guarda el historial de entrenamientos.
* `correcciones.txt`: solicitud de revision del Avance 1.

## Como ejecutarlo

1. Tener `proyecto_final.py` y `funciones.py` en la misma carpeta.
2. Ejecutar en terminal: `python3 proyecto_final.py`

## Referencias al API de Python 3

* Manejo de archivos (`open`, `with`, `file.write`): https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files
* Metodos de cadenas (`str.strip`, `str.lower`, `str.title`, `str.split`): https://docs.python.org/3/library/stdtypes.html#string-methods
* Funciones integradas (`input`, `print`, `int`, `float`, `str`, `len`, `range`): https://docs.python.org/3/library/functions.html

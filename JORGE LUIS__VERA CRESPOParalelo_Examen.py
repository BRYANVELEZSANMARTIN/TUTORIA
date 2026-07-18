"""UNIVERSIDAD AGRARIA DEL ECUADOR
EXAMEN - PRIMER PARCIAL
CARRERA: INGENIERÍA EN COMPUTACIÓN EN LINEA
MATERIA: LENGUAJE DE PROGRAMACIÓN 2
ESTUDIANTE: JORGE LUIS VERA CRESPO 2BS
 """



                                                # EJERCICIO 1: 


class Mascota:                                  # Definición de la clase Mascota para registrar los datos de la veterinaria
    def __init__(self, nombre, especie, edad):  # Constructor de la clase que recibe tres parámetros obligatorios
        self.nombre = nombre                    # Inicializa el atributo de instancia con el nombre de la mascota
        self.especie = especie                  # Inicializa el atributo de instancia con la especie 
        self.edad = edad                        # Inicializa el atributo de instancia con la edad de la mascota

    def mostrar_info(self):                     # Método encargado de imprimir en pantalla los datos de la mascota
        print(f"Nombre: {self.nombre}")         # Imprime de forma formateada el nombre guardado en el objeto
        print(f"Especie: {self.especie}")       # Imprime de forma formateada la especie guardada en el objeto
        print(f"Edad: {self.edad} años")        # Imprime de forma formateada la edad junto con el texto 'años'


                                                # Instanciación y prueba del Ejercicio 1
print("SALIDA ESPERADA - EJERCICIO 1: Clases y Objetos")  # Mensaje de cabecera para identificar la sección en consola
mascota1 = Mascota("REX", "Perro", 3)           # Crea el primer objeto mascota con datos específicos (Thor, Perro, 4)
mascota1.mostrar_info()                         # Invoca al método mostrar_info() para ver los datos de la primera mascota en consola

mascota2 = Mascota("Mishi", "Gato", 5)           # Crea el segundo objeto mascota con datos específicos (Luna, Gato, 2)
mascota2.mostrar_info()                         # Invoca al método mostrar_info() para ver los datos de la segunda mascota en consola



                                                # EJERCICIO 2: 


print("\nSALIDA ESPERADA - EJERCICIO 2: Cola con deque")  # Salto de línea y título de la sección en consola

from collections import deque                             # Importa de forma selectiva la estructura optimizada deque desde la librería estándar

cola_pacientes = deque()                                  # Inicializa una estructura de cola vacía utilizando el constructor de deque

                                                          # Registro secuencial de 10 pacientes en estricto orden de llegada al consultorio
cola_pacientes.append("Carlos Mendoza")                   # Inserta al primer paciente en llegar al final de la estructura de cola
cola_pacientes.append("Diana Sánchez")                    # Inserta al segundo paciente en llegar al final de la estructura de cola
cola_pacientes.append("Pedro Salazar")                    # Inserta al tercer paciente en llegar al final de la estructura de cola
cola_pacientes.append("Patricia Toaquiza")                # Inserta al cuarto paciente en llegar al final de la estructura de cola
cola_pacientes.append("Kevin Mosquera")                   # Inserta al quinto paciente en llegar al final de la estructura de cola
cola_pacientes.append("Cristopher Macías")                # Inserta al sexto paciente en llegar al final de la estructura de cola
cola_pacientes.append("Jorge Vera")                      # Inserta al séptimo paciente en llegar al final de la estructura de cola
cola_pacientes.append("María Belén")                      # Inserta al octavo paciente en llegar al final de la estructura de cola
cola_pacientes.append("Luis Crespo")                      # Inserta al noveno paciente en llegar al final de la estructura de cola
cola_pacientes.append("Roxana Uriña")                     # Inserta al décimo y último paciente en llegar al final de la estructura de cola

                                                          # Bucle de atención iterativo bajo el principio FIFO 
while len(cola_pacientes) > 0:                            # Evalúa la condición; el bucle continuará ejecutándose mientras queden pacientes en la cola
    paciente_actual = cola_pacientes.popleft()            # Extrae y remueve de forma segura el elemento ubicado al frente de la cola
    print(f"Atendiendo a: {paciente_actual}")             # Imprime la línea informativa indicando el nombre del paciente en atención
    
    lista_espera = list(cola_pacientes)                   # Convierte temporalmente el estado actual de la cola a una lista estándar para su impresión
    print(f"Pacientes en espera: {lista_espera}\n")       # Muestra en consola la lista con los pacientes restantes y añade un espacio visual

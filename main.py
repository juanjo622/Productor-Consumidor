from queue import Queue
from threading import Thread
import threading
import time

CAPACIDAD = 10
buffer = [-1 for i in range(CAPACIDAD)]
indice_entrada = 0
indice_salida = 0


mutex = threading.Semaphore()
espacios_vacios = threading.Semaphore(CAPACIDAD)
espacios_llenos = threading.Semaphore(0)

def productor(nombre):
    global CAPACIDAD, buffer, indice_entrada, indice_salida
    global mutex, espacios_vacios, espacios_llenos
    
    productos_producidos = 0
    contador = 0

    while productos_producidos < 20:
        espacios_vacios.acquire()
        mutex.acquire() 

        contador += 1
        buffer[indice_entrada] = contador
        indice_entrada = (indice_entrada + 1) % CAPACIDAD
        print(f"{nombre} está preparando comida #{contador}")
        
        mutex.release()
        espacios_llenos.release()

        time.sleep(1)
        productos_producidos += 1

def consumidor(nombre):
    global CAPACIDAD, buffer, indice_entrada, indice_salida
    global mutex, espacios_vacios, espacios_llenos

    productos_consumidos = 0

    while productos_consumidos < 20:
        espacios_llenos.acquire()
        mutex.acquire()   

        item = buffer[indice_salida]
        indice_salida = (indice_salida + 1) % CAPACIDAD

        print(f"El consumidor {nombre} está disfrutando la comida #{item}")
        
        mutex.release()
        espacios_vacios.release()

        time.sleep(1)
        productos_consumidos += 1

if __name__ == '__main__':
    print("Iniciando simulación de Restaurante - Productor-Consumidor")

    
    hilo_cocinero = Thread(target=productor, args=("Chef Principal",))
    hilo_cliente = Thread(target=consumidor, args=("Juanr",))
    
    hilo_cocinero.start()
    hilo_cliente.start()
    
    hilo_cocinero.join()
    hilo_cliente.join()

    print("imulación completada")
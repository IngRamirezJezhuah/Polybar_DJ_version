#!/usr/bin/env python3
#esta wea de arriba sirve para ejecutar el archivo usando el python3 del sistema
import os #esto permite verificar si existe un archivo y maneja los del sistema

#esto es para leer las estadisticas dede la cpu
with open("/proc/stat") as f: #/proc/stat es un archivo especial que el kernel actualiza constantemente
# ejemplo cpu  4705 0 4313 1362393 123 0 172 0 0 0
# cada numero representa tiempos de la cpu (en jiffies)
    cpu_times = f.readline().split() #split lo que hace es convertir eso en una lista
#extraer timepos
idle = int(cpu_times[4]) #idle es el tiempo que la cpu estuvo sin hacer nada
total = sum(map(int, cpu_times[1:])) #suma todos los tiempos

#esos por si solos no dicen nada  necesitamos comparas las dos lecturas
state_file = "/tmp/polybar_cpu" #aqui guardamos los valores
#el valor anterior del idle y el anterior del total
#polybar se ejecuta cada 1  segundos, pero el script no recuerda nadota,
#por eos lo haremos temporal con la siguiente condicional

if os.path.exists(state_file): #osea que si existe el anterior
    with open(state_file) as f: #si la segunda vez o mas que corre esto
        old_idle, old_total = map(int, f.read().split()) #le los valores y los guarde en lo que es
    diff_idle = idle - old_idle #este es  cuanto estiuvo el idle comparado al anterior
    diff_total = total - old_total # y este del tiempo trabajado en la cpu durante el ultimo segundo
    cpu = 100 * (1 - diff_idle / diff_total) if diff_total else 0 #porcentaje  cpu
#en español seria  si duff total es 0 evitamos la divicion por cero
else: #la primera vez no hay datos por lo que es cero
    cpu = 0
#guarda los valores para la siguiente ejecucion
with open(state_file, "w") as f:
    f.write(f"{idle} {total}")
#muestrame los valores
#print(f"CPU {cpu:4.1f}%")
#vamos a agregarle colores

if cpu < 40:
    color = "#9EFF61"
elif cpu < 70:
    color = "#F9E2AF"   # amarillo
else:
    color = "#F38BA8"   # rojo
# Enviar a Polybar
print(f"CPU %{{F{color}}}{cpu:4.1f}%{{F-}}")


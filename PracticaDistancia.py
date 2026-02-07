import math, os

os.system("cls")

print("-------Practica Distancia-------")

x1=float(input("Ingresa valor X1: "))
y1=float(input("Ingrese valor Y1: "))
x2=float(input("Ingrese valor X2: "))
y2=float(input("Ingrese valor Y2: "))

d=math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

print(f"\nLa distancia entre p1({x1},{y1}) y p2({x2},{y2}) es igual a : {d}")

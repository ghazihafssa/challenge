import math

x1 = float(input("Veuillez saisir la valeur de x1 :")) 
x2 = float(input("Veuillez saisir la valeur de x2 :"))
y1 = float(input("Veuillez saisir la valeur de y1 :"))
y2 = float(input("Veuillez saisir la valeur de y2 :"))

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(distance)
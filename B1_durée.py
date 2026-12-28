##Le programme demande : une durée en secondes. Il affiche : la même durée en heures, minutes et secondes.

duree = int(input("Saisir la durée de trajet du grand taxi :"))

heures = duree // 3600
reste_second = duree % 3600
minutes = reste_second // 60

print("Heures :" , heures)
print("Minutes :" , minutes)
print("Secondes :" , reste_second)


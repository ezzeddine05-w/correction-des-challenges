secondes = int(input("entrer la duree en secondes : "))

heures = secondes // 3600
reste = secondes % 3600

minutes = reste // 60
secondes_restantes = reste % 60

print(f"{heures} h {minutes:02d} min {secondes_restantes:02d} s")
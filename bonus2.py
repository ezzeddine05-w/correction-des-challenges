montant = int(input("Entrer le montant a rendre : "))

billet_50 = montant // 50
reste = montant % 50

billet_20 = reste // 20
reste = reste % 20

piece_10 = reste // 10
reste = reste % 10

piece_5 = reste // 5
reste = reste % 5

piece_2 = reste // 2
reste = reste % 2

piece_1 = reste

print(f"Billets de 50 : {billet_50}")
print(f"Billets de 20 : {billet_20}")
print(f"Pieces de 10 : {piece_10}")
print(f"Pieces de 5 : {piece_5}")
print(f"Pieces de 2 : {piece_2}")
print(f"Pieces de 1 : {piece_1}")

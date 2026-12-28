article = input("entrer votre article :")
prix = float(input("entrer la prix de l'article :"))
quantite = int(input("entrer la quantite de votre article:"))
remise = float(input("entrer la remise = "))

total = prix * quantite
remise_en_dirham = total * remise/100
montant_a_payer = total - remise_en_dirham

print(f"le total est {total:.2f}")
print(f"votre remise en dirham est {remise_en_dirham :.2f} DH")
print(f"le montant a payer est {montant_a_payer :.2f} DH ")
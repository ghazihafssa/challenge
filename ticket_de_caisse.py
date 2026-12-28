#Le programme demande : l’article, son prix, la quantité, puis la remise en %. Il affiche : le total, la remise en dirhams et le prix à payer.
article = input("Quel est article que vous voulez ?")
prix = float(input("leur prix est :"))
quantite = int(input("Combien d'article vous voulez?"))
total = prix * quantite

remise = total * 10 / 100
prix = total - remise

print("Voilà l'article que vous voulez ," , article , " , le montant à payer est :" , prix)

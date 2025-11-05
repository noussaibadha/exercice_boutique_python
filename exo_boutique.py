nom_magasin = "SockEmpire"
article = "paires de chaussettes"
prix_ht_unitaire = 5.99
stock_disponible = 20
taux_tva = 0.20
solde_client = 100.0
solde_magasin = 0.0

print(f"Bienvenue chez {nom_magasin} ! Nos {article} sont à {prix_ht_unitaire}€ HT.")
print(f"Stock actuel : {stock_disponible} unités | TVA : {taux_tva*100}%")
print(f"Solde du client : {solde_client}€ | Solde du magasin : {solde_magasin}€\n")


print(f"Prix unitaire hors taxe : {prix_ht_unitaire:.2f}€")


prix_ttc_unitaire = prix_ht_unitaire * (1 + taux_tva)
print(f"Prix unitaire toutes taxes comprises : {prix_ttc_unitaire:.2f}€")


choix_client = input("Combien de paires souhaitez-vous acheter ? ")


try:
    nb_achat = int(choix_client)
except ValueError:
    print("Erreur : veuillez saisir un nombre entier valide. Fin du programme.")
    exit()

if nb_achat <= 0:
    print("Erreur : la quantité doit être supérieure à zéro. Fin du programme.")
    exit()

if nb_achat > stock_disponible:
    print("Erreur : quantité demandée supérieure au stock. Fin du programme.")
    exit()


total_ht = prix_ht_unitaire * nb_achat
total_ttc = total_ht * (1 + taux_tva)


stock_restant = stock_disponible - nb_achat
solde_client -= total_ttc
solde_magasin += total_ttc


print("\n--- DÉTAIL DE LA COMMANDE ---")
print(f"Article : {article}")
print(f"Quantité : {nb_achat}")
print(f"Montant HT : {total_ht:.2f}€")
print(f"Montant TTC : {total_ttc:.2f}€")
print(f"Stock restant : {stock_restant}")
print(f"Solde client : {solde_client:.2f}€")
print(f"Solde magasin : {solde_magasin:.2f}€")


if stock_restant < 10:
    print("⚠️ Attention : le stock devient faible !")

if 10 < stock_restant < 15 and prix_ht_unitaire > 5:
    print("⚠️ Produit presque en rupture, pensez à réapprovisionner.")


total_ttc_str = f"{total_ttc:.2f}"
print(f"Montant TTC de la commande : {total_ttc_str} €")

# Format de facture
print("-" * 80)
print(nom_magasin)
print("-" * 80)
print("Article                                   Qté         HT")

points = "." * (40 - len(article))
print(f"{article.capitalize()} {points} {nb_achat:>3} {total_ht:>10.2f}")

print(f"Total HT : {total_ht:.2f}")
print(f"TVA : {(total_ht * taux_tva):.2f}")
print(f"Total TTC : {total_ttc:.2f}")
print("-" * 80)


print("\n--- TYPES DES VARIABLES ---")
variables = {
    "nom_magasin": nom_magasin,
    "article": article,
    "prix_ht_unitaire": prix_ht_unitaire,
    "stock_disponible": stock_disponible,
    "taux_tva": taux_tva,
    "solde_client": solde_client,
    "solde_magasin": solde_magasin,
    "nb_achat": nb_achat,
    "total_ht": total_ht,
    "total_ttc": total_ttc,
    "stock_restant": stock_restant,
    "total_ttc_str": total_ttc_str
}

for nom, valeur in variables.items():
    print(f"{nom} -> {type(valeur)}")
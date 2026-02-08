# =================================================
# PROJET 3 : APPLICATION D'ENREGISTREMENT DE VENTES
# Langage : Python
# =================================================

ventes = []

def afficher_menu():
    print("\n--------------------------------")
    print("   GESTION DES VENTES")
    print("--------------------------------")
    print("1. Enregistrer une vente")
    print("2. Afficher les ventes")
    print("3. Supprimer une vente")
    print("4. À propos")
    print("5. Quitter")
    print("--------------------------------")

def enregistrer_vente():
    produit = input("Nom du produit : ")

    try:
        quantite = int(input("Quantité : "))
        prix_unitaire = float(input("Prix unitaire : "))
    except ValueError:
        print("❌ Erreur : valeurs incorrectes.")
        return

    prix_total = quantite * prix_unitaire

    vente = {
        "produit": produit,
        "quantite": quantite,
        "prix_unitaire": prix_unitaire,
        "prix_total": prix_total
    }

    ventes.append(vente)
    print("✅ Vente enregistrée avec succès.")

def afficher_ventes():
    if not ventes:
        print("Aucune vente enregistrée.")
        return

    print("\nLISTE DES VENTES")
    for i, v in enumerate(ventes, start=1):
        print(
            f"{i}. {v['produit']} | "
            f"Qté : {v['quantite']} | "
            f"PU : {v['prix_unitaire']} | "
            f"Total : {v['prix_total']}"
        )

def supprimer_vente():
    afficher_ventes()
    if not ventes:
        return

    try:
        numero = int(input("Numéro de la vente à supprimer : "))
        if 1 <= numero <= len(ventes):
            ventes.pop(numero - 1)
            print("🗑️ Vente supprimée.")
        else:
            print("❌ Numéro invalide.")
    except ValueError:
        print("❌ Entrée non valide.")

def apropos():
    print("\n--------------------------------")
    print(" À PROPOS DE MOI")
    print("--------------------------------")

    print("Je m’appelle Abass Aaron Ahoty, étudiant en développement web.")
    print("Passionné par le numérique, l’art et la musique, j’aime apprendre et développer ma créativité à travers le web.")
    print("--------------------------------")

def main():
    while True:
        afficher_menu()
        choix = input("Votre choix : ")

        if choix == "1":
            enregistrer_vente()
        elif choix == "2":
            afficher_ventes()
        elif choix == "3":
            supprimer_vente()
        elif choix == "4":
            apropos()
        elif choix == "5":
            print("Merci d'avoir utilisé l'application.")
            break
        else:
            print("❌ Choix invalide.")

main()
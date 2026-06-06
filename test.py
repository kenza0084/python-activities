# Exercice : Gestion de stock avancée
# Objectif : Implémenter un système de gestion de stock complet en utilisant uniquement des listes (arrays).
# Chaque fonction doit être complétée par l’étudiant.

# ===============================
# Données initiales
# ===============================
from datetime import date


produits = ["toffe7", "tomate", "huile", "riz"]       # Liste des noms des produits
quantites = [50, 20, 10, 40]                          # Liste des quantités disponibles
prix = [5.5, 2.2, 12.0, 3.5]                          # Liste des prix unitaires
categories = ["confiserie", "légume", "épicerie", "épicerie"]  # Catégorie de chaque produit
dates_ajout = ["2025-09-12", "2025-09-20", "2025-09-25", "2025-09-29"]  # Dates d’ajout des produits


# 1. Afficher les produits (avec filtres)
# Afficher tous les produits ou seulement ceux d’une certaine catégorie,
# ou selon un intervalle de prix choisi par l’utilisateur.banne
def afficherTousLesproduits():
    # À compléter par l’étudiant
    for i in range(len(produits)):
        print("nom du produit :",produits[i],"sa quantité :",quantites[i],"son prix unitaire :",prix[i],"categorie :",categories[i] , "la date d ajout est :",dates_ajout[i] )

def ajouter_produit():
    # À compléter par l’étudiant
    name=input("entrer le nom du produit: ")
    
    if name in produits:
        print ("le produit existe deja ")
    else :
        qtt=input("entrer la qtt du produit")
        price=input("entrer le prix du produit")
        catego=input("entrer categorie du produit")
        produits.append(name)
        quantites.append(qtt)
        prix.append(price)
        categories.append(catego)
        dates_ajout.append(str(date.today()))
        print("produit ajoutéee avec succes ")





    

# 3. Rechercher un produit
# Rechercher un produit par mot-clé (insensible à la casse)
# et afficher les correspondances trouvées.
def rechercher_produit():
    # À compléter par l’étudiant
    produitName=input("donner le nom du produit a rechercher: ")
    for i in range (len(produits)):
        if (produitName.upper()==produits[i].upper()):
            print("produit trouvée ")
            print("nom du produit :",produits[i],"sa quantit :",quantites[i],"son prix unitaire :",prix[i],"categorie :",categories[i] , "la date d ajout est :",dates_ajout[i])
            break
        else:
            print("produit non trouvée")


# 4. Modifier un produit
# Permettre de modifier soit la quantité (ajouter/retirer), soit le prix.
# Afficher un sous-menu de modification.
def modifier_produit():
    # À compléter par l’étudiant
    name=input("le nom du produit:")
    if name in produits : 
        i = produits.index(name)
        choix = int(input("tapez 1 pour ajouter , tapez 2 pour retirer"))
        if choix ==  1:
            quantite = int(input("indiquer la quantite"))
            quantites[i] = quantites[i] + quantite
           
            
        elif choix == 2 :
            quantite = int(input("indiquer la quantite") )
            if  quantites[i] - quantite < 0 : 
                print("impossible negatif ")
            else :
                quantites[i] = quantites[i] - quantite
        else :
            print("choix invalide ")
    else:
        print("introuvable")

            















    


# 5. Supprimer un produit
# Demander le nom du produit, confirmer la suppression,
# et le retirer de toutes les listes s’il existe.
def supprimer_produit():
    # À compléter par l’étudiant
    supp = input("Donner le nom du produit à supprimer: ")
    if supp in produits:
        # Parcourir la liste avec un index
        for i in range(len(produits)):
            if produits[i] == supp:
                ok = input("Voulez-vous vraiment supprimer ? (yes/no) : ")
                if ok.lower() == "yes":
                    produits.pop(i)
                    quantites.pop(i)
                    categories.pop(i)
                    dates_ajout.pop(i)
                    prix.pop(i)
                    print(" Produit supprimé avec succès.")
                else:
                    print("Suppression annulée.")
                break  
    else:
        print("Produit n'existe pas.")

# 6. Acheter plusieurs produits
# Permettre d’ajouter plusieurs produits à un panier,
# vérifier le stock, calculer le total et mettre à jour les quantités.
def acheter_panier():
    # À compléter par l’étudiant
    panier=0
    produitAcheter=input("donner le nom de produit: ")
    if produitAcheter in produits :
        index=produits.index(produitAcheter)
        qtt=input("la quantité que vous souhaiter acheter: ")
        if qtt>quantites[index]:
            print("qtt insuffisante")
        else:
            panier=qtt*prix[index]
            print("totale de votre panier est : "+panier)
            quantites[index]=quantites[index]-qtt




# 7. Statistiques du stock
# Afficher :
# - Le produit le plus cher et le moins cher
# - La valeur totale du stock
# - Le nombre total d’articles
def statistiques_stock():
    # À compléter par l’étudiant
    pass


# 8. Trier les produits
# Trier et afficher les produits selon le critère choisi :
# par nom, par prix ou par quantité.
def trier_produits():
  



# 9. Exporter le stock
# Sauvegarder les données du stock dans un fichier texte (stock.txt)
# sous forme de tableau lisible.
def exporter_stock():
    # À compléter par l’étudiant
    pass


# 10. Menu principal
# Afficher un menu permettant d’utiliser toutes les fonctionnalités du programme.
def menu():
    # À compléter par l’étudiant

    pass
def menu():
    while True:
        print("\n===== MENU PRINCIPAL - GESTION DE STOCK =====")
        print("1. Afficher tous les produits")
        print("2. Ajouter un produit")
        print("3. Rechercher un produit")
        print("4. Modifier un produit")
        print("5. Supprimer un produit")
        print("6. Acheter plusieurs produits (panier)")
        print("7.  afficherParCategorie")
        print("0. Quitter")

        choix = input("👉 Entrez votre choix : ")

        if choix == "1":
            afficherTousLesproduits()
        elif choix == "2":
            ajouter_produit()
        elif choix == "3":
            rechercher_produit()
        elif choix == "4":
            modifier_produit()
        elif choix == "5":
            supprimer_produit()
        elif choix == "6":
            acheter_panier()
        elif choix == "7":
            afficherParCategorie()
      
        elif choix == "0":
            print("👋 Fin du programme. Merci d’avoir utilisé la gestion de stock.")
            break
        else:
            print("❌ Choix invalide. Veuillez réessayer.")


def afficherParCategorie():
    categorie=input("donner la categorie a rechercher: ")
    for i in range(len(produits)):
        if categories[i]==categorie:
            print("nom du produit :",produits[i],"sa quantit :",quantites[i],"son prix unitaire :",prix[i])



menu()
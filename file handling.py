import os
FICHIER = "contacts.txt"

# 1️⃣ AJOUTER UN CONTACT
def ajouter_contact():
    # TODO 1: Demander le nom
    # TODO 2: Demander le téléphone
    # TODO 3: Demander l'email

    # TODO 4: Ouvrir le fichier en mode ajout ("a")
    # TODO 5: Enregistrer le contact dans le fichier sous le format :
    # nom,telephone,email
    nom = input("donnez le nom de la personne concerné: ")
    num = input("donnez le numéro de la personne concerné: ") 
    mail = input("donnez le mail de la personne concerné: ")
    with open(FICHIER, "a") as f:
        f.write(f"{nom},{num},{mail}\n" )

    print("✅ Contact ajouté avec succès !")


# 2️⃣ AFFICHER TOUS LES CONTACTS
def afficher_contacts():
    if not os.path.exists(FICHIER):
        print("Aucun fichier trouvé")
        return
    with open(FICHIER, "r") as f:
        contacts=f.readlines()
    if len(contacts)==0:
        print("aucun contact enregistrer")
        return
    for contact in contacts:
        nom,num,mail=contact.strip().split(",")
        print(f"le nom  :{nom} , le numero :{num} , le mail : {mail} ")
  
    print("\n📋 Liste des contacts :")



# 3️⃣ RECHERCHER UN CONTACT PAR NOM
def rechercher_contact():
    if not os.path.exists(FICHIER):
        print("Aucun fichier trouvé")
        return
    # TODO 1: Vérifier si le fichier existe
    # Si non, afficher "Aucun fichier trouvé." et arrêter
    demande=input("qui voulez vous rechercher: ").lower()
    # TODO 2: Demander le nom à rechercher
    # TODO 3: Mettre le nom en minuscule
    trouve = False
    with open(FICHIER, "r") as contacts:
        for contact in contacts:
            nom,num,mail=contact.strip().split(",")
            if demande in nom.lower():
                print(f"contact trouvé :{nom} , le numero :{num} , le mail : {mail} ")
                trouve = True
    # TODO 4: Parcourir chaque ligne du fichier
    # - Séparer la ligne
    # - Vérifier si le nom recherché est dans le nom du contact
    # - Si trouvé, afficher les informations
    # - Mettre trouve = True
    if not trouve :
        print("contact introuvable")
    # TODO 5: Si aucun contact n'est trouvé, afficher :
    # "❌ Contact introuvable."


# 4️⃣ SUPPRIMER UN CONTACT
def supprimer_contact():
    if not os.path.exists(FICHIER):
        print("Aucun contactj trouvé")
        return
    # TODO 1: Vérifier si le fichier existe
    # Si non, afficher "Aucun fichier trouvé." et arrêter

    # TODO 2: Demander le nom à supprimer
    nouvelles_lignes = []
    supprime = False

    # TODO 3: Lire toutes les lignes
    # - Si le nom du contact est différent du nom à supprimer :
    #   ajouter la ligne dans nouvelles_lignes
    # - Sinon: mettre supprime = True

    # TODO 4: Réécrire tout le fichier avec nouvelles_lignes
    # (utiliser writelines)

    # TODO 5: Afficher
    # "✅ Contact supprimé." si trouvé
    # "❌ Contact non trouvé." sinon


# 5️⃣ MENU PRINCIPAL
def menu():
    while True:
        print("\n====== MENU ======")
        print("1. Ajouter un contact")
        print("2. Afficher les contacts")
        print("3. Rechercher un contact")
        print("4. Supprimer un contact")
        print("5. Quitter")

        choix = input("Choisissez une option : ")

        # TODO: Compléter les conditions
        # Si choix == "1" → ajouter_contact()
        # Si choix == "2" → afficher_contacts()
        # Si choix == "3" → rechercher_contact()
        # Si choix == "4" → supprimer_contact()
        # Si choix == "5" → quitter avec break
        # Sinon → afficher "Choix invalide"


#menu()
afficher_contacts()
rechercher_contact()
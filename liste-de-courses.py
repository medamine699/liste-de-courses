def afficher_menu():
    print("\n=== Menu ===")
    print("1: Ajouter un élément à la liste")
    print("2: Retirer un élément de la liste")
    print("3: Afficher la liste")
    print("4: Vider la liste")
    print("5: Quitter")

liste = []

def ajouter_element():
    """Ajoute un élément dans la liste."""
    nom = input("Entrez le nom d'un élément à ajouter à la liste de courses : ")
    liste.append(nom)
    print(f"L'élément '{nom}' a bien été ajouté à la liste.")

def supprimer(liste, noms):
    """Supprime un élément par son nom."""
    if noms in liste:
        liste.remove(noms)
        print(f"L'élément '{noms}' a été supprimé.")
    else:
        print(f"L'élément '{noms}' est introuvable!")

def affiche_liste():
    """Affiche tous les éléments avec un compteur."""
    if not liste:
        print("La liste est vide.")
    else:
        print("Voici votre liste de courses :")
        for article in liste:
            print(f"- {article}")
        print(f"Total: {len(liste)} éléments")

def clear_list():
    """Vide complètement la liste."""
    liste.clear()
    print("La liste a été vidée.")

while True:
    afficher_menu()
    choix = input("Entrez votre choix : ")
    if choix == "1":
        ajouter_element()
    elif choix == "2":
        noms = input("Entrez le nom de l'élément à supprimer : ")
        supprimer(liste, noms)
    elif choix == "3":
        affiche_liste()
    elif choix == "4":
        clear_list()
    elif choix == "5":
        print("Au revoir")
        break
    else:
        print("Choix invalide, veuillez réessayer.")
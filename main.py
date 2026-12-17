import math
from getpass import getpass

from produit import Produit
from client import Client
from sqlite_dao import SQLiteDAO
from mysql_dao import MySQLDAO


def main():

    dao = None

    try:

        print("1. SQLite")
        print("2. MySQL")

        base = input("Choisir la base : ")

        if base == "1":
            dao = SQLiteDAO()

        elif base == "2":
            password = getpass("Mot de passe MySQL : ")
            dao = MySQLDAO(password)

        else:
            print("Choix invalide.")
            return

        print("Connexion réussie.")

        while True:

            print("\n===== MENU BOUTIQUE =====")
            print("1. Ajouter un produit")
            print("2. Ajouter un client")
            print("3. Lister les produits")
            print("4. Lister les clients")
            print("5. Rechercher un client")
            print("6. Modifier le prix")
            print("0. Quitter")

            choix = input("Votre choix : ")

            try:

                if choix == "1":

                    nom = input("Nom : ").strip()
                    prix = float(input("Prix : "))

                    if not nom or not math.isfinite(prix) or prix < 0:
                        raise ValueError("Nom ou prix invalide.")

                    dao.ajouter_produit(
                        Produit(None, nom, prix)
                    )

                    print("Produit ajouté.")

                elif choix == "2":

                    nom = input("Nom : ").strip()
                    email = input("Email : ").strip().lower()

                    if not nom or "@" not in email:
                        raise ValueError("Nom ou email invalide.")

                    dao.ajouter_client(
                        Client(None, nom, email)
                    )

                    print("Client ajouté.")

                elif choix == "3":

                    for produit in dao.lister_produits():
                        print(produit)

                elif choix == "4":

                    for client in dao.lister_clients():
                        print(client)

                elif choix == "5":

                    email = input("Email : ").strip().lower()

                    client = dao.rechercher_client(email)

                    if client:
                        print(client)
                    else:
                        print("Client introuvable.")

                elif choix == "6":

                    id = int(input("ID du produit : "))
                    prix = float(input("Nouveau prix : "))

                    if not math.isfinite(prix) or prix < 0:
                        raise ValueError("Prix invalide.")

                    dao.modifier_prix_produit(id, prix)

                    print("Requête de modification exécutée.")

                elif choix == "0":

                    print("Au revoir.")
                    break

                else:
                    print("Choix invalide.")

            except Exception as e:
                print("Erreur :", e)

    except Exception as e:
        print("Erreur de connexion :", e)

    finally:

        if dao is not None:
            dao.fermer()


if __name__ == "__main__":
    main()
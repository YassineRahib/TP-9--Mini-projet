from produit import Produit
from client import Client


class MySQLDAO:

    def __init__(self, password=""):

        import mysql.connector

        self.conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password=password,
            database="boutique"
        )

    def executer(self, requete, parametres=(), lecture=False):

        curseur = self.conn.cursor()

        try:

            curseur.execute(requete, parametres)

            if lecture:
                resultat = curseur.fetchall()
                self.conn.commit()
                return resultat

            self.conn.commit()

        except Exception:
            self.conn.rollback()
            raise

        finally:
            curseur.close()

    def ajouter_produit(self, produit):

        self.executer(
            "INSERT INTO produits(nom, prix) VALUES (%s, %s)",
            (produit.nom, produit.prix)
        )

    def ajouter_client(self, client):

        self.executer(
            "INSERT INTO clients(nom, email) VALUES (%s, %s)",
            (client.nom, client.email)
        )

    def lister_produits(self):

        lignes = self.executer(
            "SELECT * FROM produits",
            lecture=True
        )

        return [Produit(*ligne) for ligne in lignes]

    def lister_clients(self):

        lignes = self.executer(
            "SELECT * FROM clients",
            lecture=True
        )

        return [Client(*ligne) for ligne in lignes]

    def rechercher_client(self, email):

        lignes = self.executer(
            "SELECT * FROM clients WHERE email = %s",
            (email,),
            lecture=True
        )

        return Client(*lignes[0]) if lignes else None

    def modifier_prix_produit(self, id, prix):

        self.executer(
            "UPDATE produits SET prix = %s WHERE id = %s",
            (prix, id)
        )

    def fermer(self):
        self.conn.close()
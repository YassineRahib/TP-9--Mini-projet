import sqlite3
from produit import Produit
from client import Client


class SQLiteDAO:

    def __init__(self):
        self.conn = sqlite3.connect("boutique.db")

        with self.conn:

            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS produits (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    prix REAL NOT NULL CHECK(prix >= 0)
                )
            """)

            self.conn.execute("""
                CREATE TABLE IF NOT EXISTS clients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nom TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE
                )
            """)

    def ajouter_produit(self, produit):

        with self.conn:
            self.conn.execute(
                "INSERT INTO produits(nom, prix) VALUES (?, ?)",
                (produit.nom, produit.prix)
            )

    def ajouter_client(self, client):

        with self.conn:
            self.conn.execute(
                "INSERT INTO clients(nom, email) VALUES (?, ?)",
                (client.nom, client.email)
            )

    def lister_produits(self):

        curseur = self.conn.execute("SELECT * FROM produits")

        return [Produit(*ligne) for ligne in curseur.fetchall()]

    def lister_clients(self):

        curseur = self.conn.execute("SELECT * FROM clients")

        return [Client(*ligne) for ligne in curseur.fetchall()]

    def rechercher_client(self, email):

        curseur = self.conn.execute(
            "SELECT * FROM clients WHERE email = ?",
            (email,)
        )

        ligne = curseur.fetchone()

        return Client(*ligne) if ligne else None

    def modifier_prix_produit(self, id, prix):

        with self.conn:
            self.conn.execute(
                "UPDATE produits SET prix = ? WHERE id = ?",
                (prix, id)
            )

    def fermer(self):
        self.conn.close()
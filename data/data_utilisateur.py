import mysql.connector
import json

class DataUtilisateur:

    def connecter_db(self):
        with open("data/config.json") as f:
            config = json.load(f)

        return mysql.connector.connect(
            host=config["host"],
            user=config["user"],
            password=config["password"],
            database=config["database"]
        )

    def ajouter_utilisateur(self, utilisateur):
        conn = self.connecter_db()
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO utilisateur (numero, nom, prenom, age)
        VALUES (%s, %s, %s, %s)
        """, (utilisateur.numero, utilisateur.nom, utilisateur.prenom, utilisateur.age))

        conn.commit()
        conn.close()

    def recuperer_utilisateurs(self):
        conn = self.connecter_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM utilisateur")
        return cursor.fetchall()
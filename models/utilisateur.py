class Utilisateur:

    def __init__(self, numero, nom, prenom, age):
        self.numero = numero
        self.nom = nom
        self.prenom = prenom
        self.age = age

    def afficher_infos(self):
        print(self.numero, self.nom, self.prenom, self.age)
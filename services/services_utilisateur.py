from data.data_utilisateur import DataUtilisateur
from models.utilisateur import Utilisateur

class ServiceUtilisateur:

    def __init__(self):
        self.data = DataUtilisateur()

    def inscrire_utilisateur(self, utilisateur):

        if not utilisateur.nom or not utilisateur.prenom:
            return False, "Champs obligatoires"

        if utilisateur.age < 18:
            return False, "Age doit être > 18"

        self.data.ajouter_utilisateur(utilisateur)
        return True, "Utilisateur ajouté"

    def lister_utilisateurs(self):

        data = self.data.recuperer_utilisateurs()

        utilisateurs = []

        for u in data:
            utilisateurs.append(Utilisateur(*u))

        return utilisateurs
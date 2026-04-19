import customtkinter as ctk
from services.services_utilisateur import ServiceUtilisateur
from models.utilisateur import Utilisateur

class ViewUtilisateur(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.service = ServiceUtilisateur()

        self.title("Gestion Utilisateurs")

        # Champs
        self.entry_num = ctk.CTkEntry(self, placeholder_text="Numéro")
        self.entry_nom = ctk.CTkEntry(self, placeholder_text="Nom")
        self.entry_prenom = ctk.CTkEntry(self, placeholder_text="Prénom")
        self.entry_age = ctk.CTkEntry(self, placeholder_text="Age")

        self.entry_num.pack(pady=5)
        self.entry_nom.pack(pady=5)
        self.entry_prenom.pack(pady=5)
        self.entry_age.pack(pady=5)

        # Bouton
        btn = ctk.CTkButton(self, text="Inscrire", command=self.inscrire)
        btn.pack(pady=10)

    def inscrire(self):

        u = Utilisateur(
            int(self.entry_num.get()),
            self.entry_nom.get(),
            self.entry_prenom.get(),
            int(self.entry_age.get())
        )

        success, msg = self.service.inscrire_utilisateur(u)

        print(msg)

        # reset champs
        self.entry_num.delete(0, 'end')
        self.entry_nom.delete(0, 'end')
        self.entry_prenom.delete(0, 'end')
        self.entry_age.delete(0, 'end')
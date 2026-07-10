# 1. Importez les bibliothèques nécessaires
import random
import tkinter as tk

# 2. Initialisez la fenêtre du jeu avec les dimensions et le titre appropriés
fenetre = tk.Tk()
fenetre.title("Jeu : Pierre, Papier, Ciseaux")
fenetre.geometry("450x450")

# 3. Définissez la couleur d'arrière-plan de la fenêtre
fenetre.configure(bg="#f0f0f0")

# 4. Créez une étiquette pour le titre du jeu et affichez-la
titre_label = tk.Label(
    fenetre, text="Pierre, Papier, Ciseaux", font=("Arial", 16, "bold"), bg="#f0f0f0"
)
titre_label.pack(pady=15)

# 5. Demandez à l'utilisateur de choisir entre pierre, papier ou ciseaux
consigne_label = tk.Label(
    fenetre, text="Faites votre choix (pierre, papier ou ciseaux) :", font=("Arial", 11), bg="#f0f0f0"
)
consigne_label.pack(pady=10)

# 6. Créez un champ d'entrée pour que l'utilisateur puisse saisir son choix
choix_utilisateur = tk.Entry(fenetre, font=("Arial", 12), justify="center")
choix_utilisateur.pack(pady=10)

# 7. Générez une sélection aléatoire pour l'ordinateur (pierre, papier ou ciseaux)
options = ["pierre", "papier", "ciseaux"]
selection_ordinateur = random.choice(options)

# 8. Attribuez la sélection générée aléatoirement à la variable comp_pick
comp_pick = selection_ordinateur


# === AJOUTS POUR RENDRE LE JEU OPÉRATIONNEL ===

# Étiquette pour afficher le résultat de la partie
resultat_label = tk.Label(fenetre, text="", font=("Arial", 12, "bold"), bg="#f0f0f0", fg="#333333")
resultat_label.pack(pady=20)

# Fonction qui va se déclencher au clic sur le bouton
def jouer():
    # On récupère le texte saisi par l'utilisateur et on le met en minuscules
    choix_joueur = choix_utilisateur.get().lower().strip()
    
    # Vérification si l'utilisateur a écrit quelque chose de valide
    if choix_joueur not in options:
        resultat_label.configure(text="Veuillez écrire : pierre, papier ou ciseaux !", fg="red")
        return

    # Logique du jeu : comparaison des choix
    if choix_joueur == comp_pick:
        texte_resultat = f"Égalité ! L'ordinateur a aussi choisi {comp_pick}."
        couleur = "orange"
    elif (choix_joueur == "pierre" and comp_pick == "ciseaux") or \
         (choix_joueur == "papier" and comp_pick == "pierre") or \
         (choix_joueur == "ciseaux" and comp_pick == "papier"):
        texte_resultat = f"Gagné ! L'ordinateur a choisi {comp_pick}."
        couleur = "green"
    else:
        texte_resultat = f"Perdu... L'ordinateur a choisi {comp_pick}."
        couleur = "red"
        
    # Mise à jour de l'affichage du résultat
    resultat_label.configure(text=texte_resultat, fg=couleur)

# Bouton pour valider le choix et lancer la fonction jouer
bouton_valider = tk.Button(fenetre, text="Valider mon choix", font=("Arial", 11, "bold"), command=jouer, bg="#4CAF50", fg="white", padx=10, pady=5)
bouton_valider.pack(pady=10)


# Cette ligne reste TOUJOURS tout à la fin de ton fichier
fenetre.mainloop()
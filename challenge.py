import random
import time
import json
from colorama import init, Fore, Style

init(autoreset=True)

FICHIER_SCORES = "scores.json"

def charger_scores():
    try:
        with open(FICHIER_SCORES, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []

def sauvegarder_score(score):
    scores = charger_scores()
    scores.append(score)
    with open(FICHIER_SCORES, "w") as f:
        json.dump(scores, f, indent=4)

def choisir_difficulte():
    print("Choisissez un niveau de difficulté :")
    print("1 - Facile (1-50)")
    print("2 - Moyen (1-100)")
    print("3 - Difficile (1-200)")
    while True:
        choix = input("Votre choix (1-3) : ")
        if choix == '1':
            return 50
        elif choix == '2':
            return 100
        elif choix == '3':
            return 200
        else:
            print(Fore.RED + "Choix invalide, recommencez.")

def jeu_dev():
    print(Fore.CYAN + "====== Bienvenue au jeu de devinette! ======")
    nom = input("Entrez votre nom : ")
    meilleur_score_essais = None
    meilleur_score_temps = None

    while True:
        max_val = choisir_difficulte()
        nombre_a_trouver = random.randint(1, max_val)
        print(f"Devinez un nombre entre 1 et {max_val}")
        #print(nombre_a_trouver) # Si vous voulez tricher
        start_time = time.time()
        essais = 0

        while True:
            try:
                devinette = int(input("Votre proposition : "))
            except ValueError:
                print(Fore.RED + "Veuillez entrer un nombre valide.")
                continue

            essais += 1

            if devinette == nombre_a_trouver:
                fin_time = time.time()
                duree = fin_time - start_time
                print(Fore.GREEN + f"Bravo {nom} ! Vous avez trouvé en {essais} essais et {duree:.2f} secondes.")
                # Mise à jour des meilleurs scores
                if (meilleur_score_essais is None or essais < meilleur_score_essais) and (meilleur_score_temps is None or duree < meilleur_score_temps):
                    print(Fore.YELLOW + "Nouveau meilleur score !")
                    meilleur_score_essais = essais
                    meilleur_score_temps = duree

                # Sauvegarde dans fichier
                score = {
                    "nom": nom,
                    "essais": essais,
                    "temps": round(duree, 2),
                    "niveau": max_val
                }
                sauvegarder_score(score)

                break
            elif devinette < nombre_a_trouver:
                print(Fore.RED + "Le nombre est plus grand que votre proposition.")
            else:
                print(Fore.RED + "Le nombre est plus petit que votre proposition.")

        rejouer = input("Voulez-vous rejouer ? (o/n) : ").lower()
        if rejouer != 'o':
            print("Merci d'avoir joué ! À bientôt.")
            break

def afficher_scores():
    scores = charger_scores()
    if not scores:
        print("Aucun score enregistré.")
        return
    print("\n----- Scores enregistrés -----")
    for s in scores:
        print(f"{s['nom']} - Niveau max {s['niveau']} - Essais: {s['essais']} - Temps: {s['temps']}s")
    print("------------------------------\n")

if __name__ == "__main__":
    #afficher_scores()
    jeu_dev()
    afficher_scores()

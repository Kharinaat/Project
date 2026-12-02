
import json
import random
import math
import csv
import matplotlib.pyplot as plt

# 1. Charger les quatre instances
def charger(nom):
    with open(nom + ".json", encoding="utf-8") as f:
        return json.load(f)

cours = charger("cours_3")
impossible = charger("impossible_3")
qualite = charger("qualite_6")
compromis = charger("compromis_10")


# 2. Vérifier une solution
def valider(objets, K, V, indices):
    if len(indices) != len(set(indices)):
        return False
    if any(i < 0 or i >= len(objets) for i in indices):
        return False

    poids = sum(objets[i][0] for i in indices)
    valeur = sum(objets[i][1] for i in indices)
    return poids <= K and valeur >= V


# 3. Calculer les scores des objets
def qualites(objets, critere="densite"):
    if critere == "valeur":
        return [v for w, v in objets]
    return [v / w for w, v in objets]


# Normalisation min-max
def normaliser(scores):
    mini, maxi = min(scores), max(scores)
    if maxi == mini:
        return [1.0] * len(scores)
    return [(q - mini) / (maxi - mini) for q in scores]


# 4. Choisir un objet parmi les candidats
def choisir(candidats, scores, T, rng):
    if T is None:  # choix uniforme
        return rng.choice(candidats)

    if T == 0:  # glouton, tirage uniforme entre les ex-aequo
        meilleur = max(scores[i] for i in candidats)
        exaequo = [i for i in candidats if scores[i] == meilleur]
        return rng.choice(exaequo)

    maximum = max(scores[i] for i in candidats)
    poids = [math.exp((scores[i] - maximum) / T)
             for i in candidats]
    total = sum(poids)
    u = rng.random() * total

    cumul = 0
    for i, p in zip(candidats, poids):
        cumul += p
        if u < cumul:
            return i
    return candidats[-1]


# 5. Une tentative de remplissage
def tentative(objets, K, V, scores, T, rng):
    indices = []
    poids_total = 0
    valeur_totale = 0

    while valeur_totale < V:
        candidats = [
            i for i, (w, v) in enumerate(objets)
            if i not in indices and poids_total + w <= K
        ]

        if not candidats:
            return None

        i = choisir(candidats, scores, T, rng)
        indices.append(i)
        poids_total += objets[i][0]
        valeur_totale += objets[i][1]

    if valider(objets, K, V, indices):
        return indices
    return None


# 6. Solveur avec un budget de tentatives
def resoudre(objets, K, V, scores, T, budget, rng):
    for _ in range(budget):
        solution = tentative(objets, K, V, scores, T, rng)
        if solution is not None:
            return "OUI", solution
    return "INCONNU", None


# PARTIE 1 : prédiction et expériences uniformes
print("PARTIE 1")
for indices in [[0, 1], [0], [1, 2]]:
    poids = sum(cours["objets"][i][0] for i in indices)
    valeur = sum(cours["objets"][i][1] for i in indices)
    print(indices, "Poids =", poids, "Valeur =", valeur,
          "Valide =", valider(cours["objets"], 6, 10, indices))

for graine in [101, 202, 303]:
    rng = random.Random(graine)
    succes = sum(
        tentative(cours["objets"], 6, 10,
                  [1] * 3, None, rng) is not None
        for _ in range(300)
    )
    print("Graine", graine, "Succès uniformes :", succes, "/ 300")

print("Instance impossible :", resoudre(
    impossible["objets"], 6, 11,
    [1] * 3, None, 300, random.Random(101)
)[0])


# PARTIE 2 : probabilités de la question 5
print("\nPARTIE 2")
scores_cours = qualites(cours["objets"], "densite")
T_question = 0.10
maximum = max(scores_cours)
poids_softmax = [math.exp((q - maximum) / T_question)
                 for q in scores_cours]
probabilites = [p / sum(poids_softmax) for p in poids_softmax]
print("Densités A, B, C :", scores_cours)
print("Probabilités A, B, C :", probabilites)
print("Avec u = 0.60, choix :", 
      ["A", "B", "C"][next(
          i for i, cumul in enumerate(
              [sum(probabilites[:j+1]) for j in range(3)]
          ) if 0.60 < cumul
      )])

# Comparaison sur qualite_6
for critere in ["valeur", "densite"]:
    scores = qualites(qualite["objets"], critere)
    if critere == "densite":
        scores = normaliser(scores)
    resultat = tentative(
        qualite["objets"], 10, 25, scores, 0,
        random.Random(101)
    )
    print("Glouton", critere, ":", resultat)


# PARTIE 3 : expériences sur compromis_10
objets = compromis["objets"]
scores = normaliser(qualites(objets, "densite"))

reglages = [
    ("Uniforme", None),
    ("Glouton", 0),
    ("T=0.05", 0.05),
    ("T=0.15", 0.15),
    ("T=0.30", 0.30),
    ("T=0.70", 0.70),
    ("T=2", 2.0)
]

lignes = []
taux = {}

for nom, temperature in reglages:
    total_succes = 0
    total_essais = 0

    for graine in [101, 202, 303]:
        rng = random.Random(graine)
        succes = sum(
            tentative(objets, 6, 10, scores, temperature, rng)
            is not None
            for _ in range(300)
        )
        total_succes += succes
        total_essais += 300

        lignes.append([nom, graine, succes, 300,
                       succes / 300])

    taux[nom] = total_succes / total_essais
    print(nom, ":", total_succes, "/", total_essais,
          "soit", round(100 * taux[nom], 2), "%")


# Enregistrer le CSV
with open("resultats.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["reglage", "graine", "succes",
                     "tentatives", "taux_succes"])
    writer.writerows(lignes)

print("\nFichier resultats.csv créé.")


# Tracer la courbe
noms = list(taux.keys())
valeurs = [100 * taux[n] for n in noms]

plt.figure(figsize=(9, 5))
plt.bar(noms, valeurs)
plt.ylabel("Taux de succès (%)")
plt.xlabel("Stratégie")
plt.title("Comparaison des stratégies - compromis_10")
plt.ylim(0, 100)
plt.grid(axis="y")
plt.show()

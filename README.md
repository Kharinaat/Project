<!--
  MODÈLE DE COMPTE RENDU — Hackathon « Sac à dos 0–1 » (ISPM, Algorithmique avancée)
  1. Copiez ce fichier à la racine du dépôt de votre GROUPE sous le nom README.md.
  2. Remplacez chaque « … » et complétez chaque tableau.
  3. Ne supprimez aucune section : écrivez « Non traité » si besoin.
  4. Les chiffres doivent provenir de vos fichiers CSV, pas d'une estimation.
  Vous pouvez supprimer ce commentaire.
-->

# Sac à dos 0–1 — compte rendu

**Groupe :** Aingana · **Mention et niveau :** IGGLIA M1

| Membre (NOM, prénom) | Compte GitHub |
|---|---|
| RANDRIAMANANA Fenoaina Kharinat | @kharinaat |
| RAZAFINTSALAMA Oeli | @razafintsalamaoeli-ops |

| | |
|---|---|
| **Dépôt** | https://github.com/Kharinaat/Project |
| **Adresse renseignée dans le [formulaire de rendu](https://docs.google.com/forms/d/e/1FAIpQLSfdw0EA7a1sWar1eDTjVG7BGPA1To9a1hycb2p0MtQXJVK3vQ/viewform)** | Oui |
| **Date du dernier commit** |02/12/2026 |

Sujet : [github.com/AndryRAB/hackathon-sac-a-dos](https://github.com/AndryRAB/hackathon-sac-a-dos) · ISPM — [www.ispm-edu.com](https://www.ispm-edu.com)

---

## 0. Reproduire nos résultats

| | |
|---|---|
| **Langage et version** | Python |
| **Bibliothèques utilisées** (et pourquoi) | `json` pour lire les instances JSON ; `random` pour les tirages pseudo-aléatoires ; `math` pour le calcul softmax ; `csv` pour enregistrer les mesures ; `matplotlib.pyplot` pour tracer le graphique  |
| **Générateur pseudo-aléatoire** | `random.Random(graine)` de la bibliothèque standard Python ; un générateur est initialisé avec chaque graine |
| **Graines** | 101, 202 et 303 |
| **Tentatives par graine et par réglage** | 300 |

Commandes pour relancer chaque expérience, depuis la racine du dépôt :

```
Ouvrir le notebook Google Colab du groupe et exécuter toutes les cellules dans l’ordre. Le code utilisé pendant les essais doit être ajouté au dépôt (par exemple sous la forme d’un notebook `.ipynb` ou d’un fichier Python) avant le rendu.
```

Organisation du dépôt (un mot par fichier ou dossier) :

```
README.md
[notebook ou fichier source à ajouter]
resultats.csv
courbe.png
instances/
```

Format de nos fichiers CSV (une ligne par réglage et par graine) : colonnes et sens de chacune.

 `reglage` désigne la stratégie ou la température ; `graine` est la graine pseudo-aléatoire ; `succes` est le nombre de tentatives réussies ; `tentatives` est le nombre de tentatives exécutées ; `taux_succes` est le quotient `succes / tentatives`. Le fichier contient une ligne par réglage et par graine.

---

## 1. Partie 1 — valider et construire une tentative uniforme

### Question 1 — à la main, sur `cours_3` (K = 6, V = 10)

| Décision x | Ensemble | Poids emporté Σ wᵢxᵢ | Valeur emportée Σ vᵢxᵢ | Verdict du validateur (et raison) |
|---|---|---|---|---|
| (1, 1, 0) | {A, B} | 7 | 12 | Invalide : le poids dépasse la capacité 6 |
| (1, 0, 0) | {A} | 4 | 7 | Invalide : la valeur 7 est inférieure à la cible 10 |
| (0, 1, 1) | {B, C} | 6 | 10 | Valide : poids inférieur ou égal à 6 et valeur supérieure ou égale à 10 |

**Prédiction** de la probabilité de succès d'une tentative uniforme, avec le raisonnement :

Au premier tirage, les trois objets A, B et C sont admissibles. Si A est choisi, il reste une capacité de 2, donc aucun autre objet ne peut être ajouté : la tentative échoue. Si B est choisi en premier, C peut ensuite être choisi et la cible est atteinte. Le même raisonnement vaut si C est choisi en premier. La probabilité théorique de succès est donc de 2 possibilités favorables sur 3, soit **2/3 ≈ 66,67 %**.

### Questions 2 et 3 — nos choix d'implémentation

- Représentation des objets, d'une décision x et d'un témoin : les objets sont représentés par des couples `[poids, valeur]` dans une liste. Une décision est représentée par la liste des indices sélectionnés. Un témoin est une liste d’indices dont le poids total ne dépasse pas la capacité et dont la valeur totale atteint la cible.
- Ce que vérifie notre fonction de validation, dans quel ordre : la fonction `valider` vérifie d’abord que les indices ne sont pas répétés et qu’ils sont valides, puis calcule le poids et la valeur totaux. Elle retourne `True` si les deux contraintes sont respectées.
- Comment notre tentative liste les candidats (xⱼ = 0 et wⱼ + Σ wᵢxᵢ ≤ K) et s'arrête :  à chaque étape, le programme construit la liste des objets non encore choisis qui peuvent encore entrer dans le sac sans dépasser la capacité. Il en choisit un uniformément. La tentative s’arrête dès que la cible est atteinte ou lorsqu’il n’existe plus de candidat admissible.


### Premier contrôle

| Instance | Graine | Tentatives | Succès | Taux |
|---|---|---|---|---|
| `cours_3` | 101 | 300 | 196 | 65,33 % |
| `cours_3` | 202 | 300 | 198 | 66,00 % |
| `cours_3` | 303 | 300 | 201 | 67,00 % |
| **Total** | | **900** | **595** | **66,11 %** |

Écart entre notre prédiction et notre mesure, et explication :

la prédiction théorique est de 66,67 %, tandis que le taux mesuré est de 66,11 %. L’écart est faible (environ 0,56 point de pourcentage) et s’explique par la variabilité normale d’un nombre fini de tirages aléatoires.

Notre solveur à budget sur `cours_3` et sur `impossible_3` (budget utilisé, réponse obtenue, témoin éventuel) :

le code a été exécuté sur `impossible_3` avec un budget de 300 tentatives et la graine 101 ; il a renvoyé `INCONNU`. Le résultat du solveur à budget sur `cours_3` n’a pas été conservé dans les résultats transmis.


**Pourquoi le solveur renvoie-t-il `INCONNU` quand toutes les tentatives échouent ? Que peut-on conclure, et que ne peut-on pas conclure ?**

 Parce que le solveur n’a trouvé aucun témoin pendant le nombre limité de tentatives. Cela ne prouve pas, à lui seul, qu’aucune solution n’existe : une solution peut ne pas avoir été tirée. Pour `impossible_3`, l’instance indique un optimum de 10 alors que la cible est 11 ; on sait donc, grâce à cette information, que la cible est effectivement impossible à atteindre.

---

## 2. Partie 2 — du score au tirage

### `qualite_6` : prévision AVANT exécution

- Premier choix du glouton par valeur : … ; conséquence sur le remplissage :  le premier choix est le gros objet de poids 9 et de valeur 19, car sa valeur est la plus élevée. Il ne reste qu’une capacité de 1, insuffisante pour ajouter un petit objet de poids 2 ; la cible 25 n’est donc pas atteinte.
- Premier choix du glouton par densité : … ; conséquence sur le remplissage : les cinq petits objets ont une densité de 5/2 = 2,5, supérieure à celle du gros objet (19/9 ≈ 2,11). Le choix des petits objets permet d’en prendre cinq, pour un poids total de 10 et une valeur totale de 25 : la cible est atteinte.


### Question 4 — notre tirage pondéré

Comment nous calculons les probabilités, le cumul et le cas où les arrondis empêchent tout dépassement :

Le tirage softmax transforme les scores des objets admissibles en poids positifs à l’aide de l’exponentielle, puis divise chaque poids par leur somme pour obtenir des probabilités dont la somme vaut 1. Le programme tire un nombre aléatoire et le compare aux probabilités cumulées pour sélectionner l’objet. Pour limiter les problèmes numériques, il soustrait le score maximal avant de calculer les exponentielles. Si le parcours des probabilités cumulées n’identifie aucun objet à cause des arrondis, le programme retourne le dernier candidat.

### Question 5 — calcul à la main (`cours_3`, densités brutes, T = 0,10)

(Les densités sont : A = 7/4 = 1,75 ; B = 5/3 ≈ 1,6667 ; C = 5/3 ≈ 1,6667.)

| Objet | Densité qᵢ | aᵢ | Pᵢ | Cumul |
|---|---|---|---|---|
| A | 1,7500 | 1,0000 | 0,5350 | 0,5350 |
| B | 1,6667 | 0,4346 | 0,2325 | 0,7675 |
| C | 1,6667 | 0,4346 | 0,2325 | 1,0000 |

Somme des probabilités : 1,0000 (à l’arrondi près).  · Objet tiré pour u = 0,60 : B car 0,60 se situe entre le cumul de A (environ 0,5350) et celui de A + B (environ 0,7675).


### Question 6 — vérification et mesures

Vérification du tirage pondéré sur une liste fixe (nombre de tirages, fréquences observées et probabilités attendues) :

| Objet | Probabilité attendue | Fréquence observée |
|---|---|---|
| A | … | … |
| B | … | … |
| C | … | … |

Les fréquences observées sur une série dédiée de tirages n’ont pas été fournies.

Mesures sur `qualite_6` (scores normalisés) :

| Politique | Succès / tentatives | Taux |
|---|---|---|
| Uniforme | Non mesuré | Non mesuré |
| Glouton par valeur | Une tentative affichée : échec | Non mesuré |
| Glouton par densité | Une tentative affichée : succès | Non mesuré |

Les gloutons se sont-ils comportés comme prévu ? Comparaison des deux qualités :

sur l’essai affiché, le glouton par valeur choisit le gros objet et bloque le remplissage du sac. Le glouton par densité privilégie les petits objets et atteint la cible. Il faut réaliser les mesures répétées demandées pour comparer leurs taux de réussite statistiquement.


---

## 3. Partie 3 — trouver un réglage et le justifier

Avant de mesurer, sur `compromis_10` : que se passe-t-il si le tirage favorise presque toujours le plus grand score ? Et si les dix objets sont presque équiprobables ?

Sur `compromis_10`, si le tirage favorise presque toujours le plus grand score, il choisit l’objet A (densité 7/4 = 1,75). Après cet objet, la capacité restante est 2 et aucun autre objet ne peut être ajouté : la tentative échoue. Si les objets deviennent presque équiprobables, le comportement se rapproche du tirage uniforme ; les chances de trouver la combinaison B + C diminuent par rapport à une température intermédiaire qui favorise les objets utiles sans choisir systématiquement A.


### Question 7 — mesures (graines 101, 202, 303 ; 300 tentatives par graine)

| Réglage | Succès / tentatives (total des 3 graines) | Taux |
|---|---|---|
| Uniforme | 19 / 900 | 2,11 % |
| Glouton par densité (T = 0) | 0 / 900 | 0,00 % |
| T = 0,05 | 341 / 900 | 37,89 % |
| T = 0,15 | 503 / 900 | 55,89 % |
| T = 0,30 | 390 / 900 | 43,33 % |
| T = 0,70 | 121 / 900 | 13,44 % |
| T = 2 | 42 / 900 | 4,67 % |

### Question 8 — courbe et analyse

![Taux de succès en fonction de T](https://github.com/Kharinaat/Project/blob/main/Courbe.png)

**Meilleur réglage essayé :** T = 0,15, avec 503 succès sur 900 tentatives, soit 55,89 %.

**Explication de sa position** (rôle du premier choix, objets encore admissibles au deuxième tirage) :

à T = 0, le glouton choisit toujours l’objet ayant le score maximal. Il choisit A en premier ; il ne reste ensuite pas assez de capacité pour ajouter B ou C, ce qui explique le taux nul. À une température intermédiaire comme 0,15, le tirage favorise encore les objets de meilleur score mais peut choisir B ou C en premier. L’autre objet de cette paire reste alors admissible et permet d’atteindre la cible avec un poids total de 6 et une valeur totale de 10. À température élevée, les objets de faible densité sont davantage sélectionnés, ce qui réduit le taux de réussite. Parmi les températures testées, 0,15 donne le meilleur résultat sur cette instance et ce protocole.

---

## 4. Approfondissement (facultatif)

**Non traité.**

---

## 5. Lien avec l'IA

En deux phrases : quelle partie du tirage serait réutilisable pour choisir le prochain token d'un modèle de langage, et d'où proviendraient alors les scores ?

Le mécanisme de tirage pondéré pourrait être réutilisé pour sélectionner le prochain token parmi plusieurs tokens candidats. Dans un modèle de langage, les scores proviendraient du modèle lui-même (par exemple ses logits), puis seraient transformés en probabilités avant le tirage.

---

## 6. Conclusion

Quelle stratégie trouve le plus souvent une solution avec un budget fixé, et dans quelles conditions ? Appuyez chaque affirmation sur un chiffre mesuré.

Sur l’instance `compromis_10`, la meilleure stratégie parmi celles testées est le softmax avec T = 0,15 : elle obtient 503 succès sur 900 tentatives, soit 55,89 %. Le glouton par densité obtient 0 % et le tirage uniforme 2,11 %. Les températures trop élevées donnent également de moins bons résultats. Ces résultats montrent qu’un réglage intermédiaire, qui équilibre préférence pour les bons scores et exploration, est le plus efficace parmi les réglages testés sur cette instance. Cette conclusion ne doit pas être généralisée à toutes les instances sans expériences supplémentaires.

---

## 7. Transparence sur l'usage de l'IA

> Les outils d'IA sont **autorisés**, à condition d'être **déclarés ici en totalité**. Un usage non déclaré est sanctionné. Une déclaration honnête n'est jamais pénalisée en elle-même. Chaque membre doit pouvoir expliquer à l'oral tout le code rendu, y compris celui produit avec une IA.

Cochez une case :

- [ ] Aucun membre du groupe n'a utilisé d'outil d'IA pour ce hackathon.
- [x] Un ou plusieurs membres ont utilisé des outils d'IA, détaillés ci-dessous.

### Outils utilisés

| Membre | Outil (nom, version ou modèle) | Usage (comprendre, concevoir, coder, déboguer, rédiger, traduire…) | Parties concernées (fichiers, fonctions, questions) |
|---|---|---|---|
| Kharinat | ChatGpt | comprendre, coder | fichiers, fonctions |
| Oeli | ChatGpt | concevoir , coder | fonctions, rédiger |

### Principales invites (prompts)

Copiez les invites les plus importantes, telles qu'elles ont été écrites, en indiquant le membre concerné. Ajoutez le lien de partage de la conversation si l'outil le permet.

1. « Guide-nous pour la prochaine étape. » https://chatgpt.com/share/6b0ffc17-872c-83ea-8f74-befd375abc71?ogimg=plain 
2. « Tu peux me compléter le readme ? »

### Ce que nous avons fait des réponses

| Partie | Repris tel quel | Modifié (comment, pourquoi) | Rejeté (pourquoi) |
|---|---|---|---|
| Code et explications | Certaines explications et la structure générale du programme ont servi de base | À compléter après vérification et adaptation du code par le groupe | À compléter |
| Compte rendu | Les tableaux et analyses ont été préparés à partir des résultats affichés par Colab | Les informations manquantes ont été signalées comme non traitées plutôt que remplacées par des chiffres estimés | -

### Comment nous avons vérifié

Tests, calculs à la main, comparaison avec la théorie… Indiquez au moins une erreur ou limite repérée dans une réponse d'IA, ou dites qu'il n'y en a pas eu.

Nous avons exécuté le programme dans Google Colab et comparé les résultats aux calculs manuels sur `cours_3`. Nous avons vérifié que B + C pèse 6 et vaut 10, que la somme des probabilités softmax de la question 5 vaut environ 1 et que le tirage avec u = 0,60 sélectionne B. Nous avons également comparé les taux affichés aux nombres de succès et aux 900 tentatives. Les mesures dédiées de la question 6 sur `qualite_6` restent à effectuer.

---

## 8. Répartition du travail

| Membre | Contributions principales (parties, fichiers, fonctions) |
|---|---|
| Oeli | fichiers , fonctions, parties |
| Kharinat | parties , fichiers |


---

## 9. Autres aides

Personnes consultées hors du groupe, sites, documentation, livres :

…

---

Nous certifions que ce compte rendu décrit fidèlement le travail du groupe, que la section 7 est complète et que chacun de nous peut expliquer tout le code rendu.

| Membre | Date |
|---|---|
| RANDRIAMANANA Kharinat | 02/12/2026 |
| RAZAFINTSALAMA Oeli | 02/12/2026 |


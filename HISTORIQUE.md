# Historique des séances

Ce fichier résume les séances passées, pour pouvoir reprendre le travail sur un autre ordinateur.
À lire avec [Claude.md](Claude.md) (les règles : Claude est le prof, il ne code pas à ma place) et [PROGRESSION.md](PROGRESSION.md) (les notions apprises et les points à revoir).

Dernière mise à jour : 10 décembre 2026.

Dépôt GitHub : https://github.com/Timo91080/mon-club-foot

---

## 1. Où on en est exactement

**Étape 3 (le match). Les notions 1 et 2 sont terminées, la notion 3 n'est pas commencée.**

| Notion | Contenu | État |
|---|---|---|
| 1 | Les conditions (`if` / `elif` / `else`) | ✅ Terminée, questions de vérification réussies |
| 2 | `import` et le module `random` (`randint`, `random`, `choice`) | ✅ Terminée, question de vérification réussie avec un coup de pouce |
| 3 | Les boucles sur un nombre de tours (`range`, `while`), pour jouer les 90 minutes | ⏭️ Prochaine notion, **à démarrer seulement quand je le dis** |
| 4 | La classe `Match` | ⏳ |

**Ce qu'il y a dans `joueur.py` aujourd'hui :**
- `import random` en haut du fichier.
- Classe `Joueur` : `__init__`, `note_generale`, `peut_jouer` (`return not self.blesse`), `niveau_joueur` (`"Star"`, `"Titulaire"` ou `"Remplaçant"`), `tirer` (`return random.random() < (self.tir / 100)`).
- Classe `Equipe` : `__init__`, `ajouter_joueur`, `force_equipe` (avec une clause de garde pour une équipe vide), `choisir_tireur` (`return random.choice(self.joueurs)`).
- En bas du fichier, les tests : création de `equipe_a` (Doué blessé, Mbappé, Dembélé, Messi, Ronaldo, Neymar, Haaland, Kanté), tirage d'un tireur, boucle qui affiche le nom, le niveau et « peut jouer » de chaque joueur, puis une `equipe_b` vide (force = 0).
- Le haut du fichier contient les anciens exercices des étapes 0 à 2, en commentaire.

**Reste en suspens :**
- Nettoyage facultatif : trois retraits ne sont pas des multiples de 4 espaces (les `return` de `note_generale`, de `niveau_joueur` et de la clause de garde de `force_equipe`).
- Bonus laissé de côté : un joueur à 10 en tir qui tire plusieurs fois. Il deviendra facile avec les boucles de la notion 3.
- Le bonus `afficher_compo` de l'étape 2 n'a pas été fait.
- Le 8 décembre, Claude a créé un `README.md` avec le lien GitHub, mais il n'a jamais été committé et il n'existe plus dans le dossier. Il faudra le recréer si je le redemande.

---

## 2. Déroulé des séances

### Étape 0 : mise en route ✅
- Python est installé en deux versions : `python` lance la 3.12.6, `py` lance la 3.13.2. On utilise toujours `python`. Windows 11, VS Code, terminal PowerShell.
- Premier script : `bonjour.py` (trois `print` avec la fiche du PSG).

### Étape 1 : les joueurs ✅
- Variables et types, `/` et `//`, `type()`.
- Fonction `calculer_note_generale`, puis `return` et `print`, `None`, variables locales, docstring et `help()`.
- Classe `Joueur` : `__init__`, `self`, attributs, méthode `note_generale()`, instances `doue` et `mbappe`.
- Erreurs rencontrées et expliquées : `NameError` (fonction appelée avant sa définition, variable locale utilisée hors de la fonction), `IndentationError`, `TypeError: Joueur() takes no arguments` (méthodes pas indentées dans la classe).

### Étape 2 : les équipes ✅
- Listes : index, index négatifs, `len`, `append`, `in`, `IndexError`. Une liste contient les objets eux-mêmes, pas des copies (adresses `0x...`).
- Boucle `for`, accumulateur, `+=`, `enumerate(..., start=1)`, `SyntaxError` (virgule oubliée).
- Classe `Equipe` (composition) : `self.joueurs = []`, `ajouter_joueur`, `force_equipe`.
- J'ai accepté une suggestion automatique de VS Code (`sum(... for ...)` avec un `if/else` sur une ligne) sans la comprendre. Je l'ai remplacée par mon propre code. Conseil reçu : désactiver les suggestions automatiques pendant l'apprentissage.
- J'ai demandé une fiche de révision (exemples pour les listes, `for`, `enumerate`, l'accumulateur, la composition et `is`). Conseil : la retaper dans un fichier `revision.py`.

### Étape 3 : le match 🔄
**Notion 1, les conditions :**
- `if` / `elif` / `else`, `and` / `or` / `not`, comparaisons enchaînées, liste vide = « faux ».
- Clause de garde (on traite le cas particulier en haut de la méthode, puis `return`).
- Longue explication sur **pourquoi la position du `return` change le résultat** :
  - un `return` dans le `for` arrête la méthode au premier tour (j'avais obtenu 11.46 au lieu de 79.36) ;
  - Python exécute à la lettre, il ne devine pas l'intention ;
  - un `return` dans une boucle est parfois voulu, pour une recherche (exemple `premier_disponible`).
- `peut_jouer` écrite d'abord avec un `if`, puis simplifiée en `return not self.blesse`.
- J'ai d'abord mal répondu sur l'ordre des `elif` (`>= 78` avant `>= 85`), puis j'ai compris que Python s'arrête au premier test vrai.
- Astuce apprise : déboguer avec un `print` temporaire dans la boucle.

**Notion 2, le module `random` :**
- `import random`, puis `randint(a, b)` (bornes incluses), `random()` (sans argument) et `choice(liste)`.
- Méthodes `tirer` et `choisir_tireur`, écrites en une ligne chacune.
- J'ai bloqué sur le test (`tireur = equipe_a.choisir_tireur()`, puis le nom et le tir dans un seul `print`). La solution m'a été donnée et expliquée.
- Ce qui me bloquait vraiment : je croyais que réutiliser la variable `tireur` refaisait le tirage au sort. En fait, `fonction()` avec des parenthèses refait l'action, alors que `tireur` sans parenthèses relit juste ce qui est rangé dans la variable (« relire la feuille de match ne relance pas la pièce »).

### Git (en avance sur l'étape 4)
- J'ai fait mes premiers commits et push depuis VS Code. Le dernier s'appelle « Ajout des modif » (10 décembre).
- Problème rencontré : le commit semblait « lent ». En fait, Git attendait le message dans l'onglet `COMMIT_EDITMSG`. Il faut écrire le message sur la ligne 1, **sans `#`**, enregistrer puis fermer l'onglet.
- Les notions Git (commit, push, pull, historique) restent à expliquer proprement à l'étape 4.

---

## 3. Comment on travaille (ce qui marche bien avec moi)

- **Les tableaux « tour par tour »** pour dérouler une boucle m'aident beaucoup à comprendre.
- **Les comparaisons avec le foot** (le kiné qui passe voir chaque joueur, l'arbitre qui siffle la fin, la fiche joueur vierge pour une classe, la feuille de match…).
- **Tester moi-même** une hypothèse (modifier, lancer, observer, remettre) marche mieux que de lire une explication.
- **Des indices de plus en plus précis.** Quand je bloque plusieurs fois sur l'indentation, un « squelette » en français avec le nombre d'espaces par ligne m'aide.
- Je ne vois pas toujours la sortie du terminal dans le chat : Claude lit `joueur.py` et le lance lui-même avec `python joueur.py` pour voir le résultat.

## 4. Mes tendances à surveiller

- **L'indentation** : c'est mon erreur la plus fréquente (mauvais nombre d'espaces, `return` au mauvais niveau, code d'utilisation placé dans la classe).
- **Classe, objet et liste** : je confonds parfois à qui appartient une méthode (`equipe_a.niveau_joueur()`, `equipe_a.joueurs.nom`).
- **Variable ou appel de fonction** : bien vérifier que je sais si une ligne refait une action ou relit un résultat déjà rangé.
- **Je réponds souvent « quoi » sans « pourquoi »** aux questions de vérification. Il faut me redemander l'explication.
- **Je saute parfois des points de la consigne** ou j'oublie de tester ce que je viens d'écrire.
- **Les suggestions automatiques** de VS Code et le bouton ✨ : penser à écrire mon code et mes messages de commit moi-même.

---

## 5. Pour reprendre sur un autre PC

1. Sur l'ancien PC : vérifier que tout est committé et envoyé sur GitHub (`git status` doit dire « nothing to commit », puis `git push`).
2. Sur le nouveau PC : installer Python (au moins 3.12), VS Code et Git.
3. Récupérer le projet : `git clone https://github.com/Timo91080/mon-club-foot.git`. Si le projet est déjà sur le PC, un `git pull` dans le dossier suffit.
4. Ouvrir le dossier `mon-club-foot` dans VS Code, lancer Claude Code et lui dire :
   > « Lis Claude.md, PROGRESSION.md et HISTORIQUE.md, puis fais-moi un rappel de là où on en était. »

# Historique des séances

Ce fichier résume les séances passées, pour pouvoir reprendre le travail sur un autre ordinateur.
À lire avec [Claude.md](Claude.md) (les règles : Claude est le prof, il ne code pas à ma place) et [PROGRESSION.md](PROGRESSION.md) (les notions apprises et les points à revoir).

Dernière mise à jour : 10 décembre 2026 (fin de la notion 3).

Dépôt GitHub : https://github.com/Timo91080/mon-club-foot

---

## 1. Où on en est exactement

**Étape 3 (le match). Les notions 1, 2 et 3 sont terminées, la notion 4 n'est pas commencée.**

| Notion | Contenu | État |
|---|---|---|
| 1 | Les conditions (`if` / `elif` / `else`) | ✅ Terminée, questions de vérification réussies |
| 2 | `import` et le module `random` (`randint`, `random`, `choice`) | ✅ Terminée, question de vérification réussie avec un coup de pouce |
| 3 | Les boucles sur un nombre de tours (`for` + `range`, puis `while`) | ✅ Terminée, questions de vérification réussies |
| 4 | La classe `Match` | ⏭️ Prochaine notion, **à démarrer seulement quand je le dis** |

**Ce qu'il y a dans `joueur.py` aujourd'hui :**
- `import random` en haut du fichier.
- Classe `Joueur` : `__init__`, `note_generale`, `peut_jouer` (`return not self.blesse`), `niveau_joueur` (`"Star"`, `"Titulaire"` ou `"Remplaçant"`), `tirer` (`return random.random() < (self.tir / 100)`).
- Classe `Equipe` : `__init__`, `ajouter_joueur`, `force_equipe` (avec une clause de garde pour une équipe vide), `choisir_tireur` (`return random.choice(self.joueurs)`).
- Ensuite, les tests : création de `equipe_a` (Doué blessé, Mbappé, Dembélé, Messi, Ronaldo, Neymar, Haaland, Kanté), tirage d'un tireur, boucle qui affiche le nom, le niveau et « peut jouer » de chaque joueur, puis une `equipe_b` vide (force = 0).
- **Le match (notion 3, `for` + `range`)** : `comptage_buts = 0` et `score = "0 - 0"` avant la boucle, puis `for minute in range(1, 91):`. À chaque minute, il y a 5 % de chances d'occasion (`random.random() < 0.05`). En cas d'occasion, un tireur est choisi et tire. S'il marque, on ajoute un but, on met le score à jour avec un f-string et on affiche le buteur. Le score final est affiché après la boucle.
- **Le joueur maladroit (notion 3, `while`)** : Palmer (10 en tir) frappe `while not but_marque:` et compte ses tentatives à chaque tour, puis le nombre de tirs est affiché.
- Le haut du fichier contient les anciens exercices des étapes 0 à 2, en commentaire.

**Reste en suspens :**
- Les modifications de la notion 3 (`joueur.py` et `PROGRESSION.md`) ne sont **pas encore committées** à la fin de la séance du 10 décembre.
- Nettoyage facultatif : quelques retraits ne sont pas des multiples de 4 espaces (les `return` de `note_generale`, de `niveau_joueur` et de la clause de garde de `force_equipe`).
- Petit détail : le message du match dit « Score actuel » alors que c'est le score final.
- À garder pour la notion 4 : `choisir_tireur` peut choisir Doué, qui est blessé (il a marqué pendant des matchs simulés). `peut_jouer` existe, mais elle n'est pas encore utilisée pour choisir le tireur.
- Le bonus `afficher_compo` de l'étape 2 n'a pas été fait.
- Le 8 décembre, Claude a créé un `README.md` avec le lien GitHub, mais il n'a jamais été committé et il n'existe plus dans le dossier. Il faudra le recréer si je le redemande.

---

## 2. Déroulé des séances

### Étape 0 : mise en route ✅
- Python : sur l'**ancien PC**, `python` lançait la 3.12.6 et `py` la 3.13.2. Sur le **PC actuel** (depuis le 10 décembre), `python` lance la **3.14.5** (`py --list` affiche aussi une 3.11). On utilise toujours `python`. Windows 11, VS Code, terminal PowerShell.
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

**Notion 3, les boucles (séance du 10 décembre, sur le nouveau PC) :**
- **Première partie, `for` + `range`** (comparaison : le chrono de l'arbitre, la minute 91 n'est jamais jouée). Points vus : la fin du `range` est exclue alors que `randint` inclut ses bornes, `_` pour un numéro inutilisé, et le f-string (`f"{comptage_buts} - 0"`, que j'ai utilisé de moi-même).
- Exercice des 90 minutes, construit petit à petit (A : la boucle seule, B : l'occasion à 5 %, C : le tir et le score). Bugs rencontrés et corrigés :
  - j'ai d'abord placé la boucle au milieu du fichier, avant la création de `equipe_a` ;
  - mon 2e `if` (le tir) était au même niveau que le 1er (l'occasion) au lieu d'être dedans : un tir à chaque minute, environ 80 buts par match ;
  - le score était rangé dans une variable mais jamais affiché, puis affiché dans le `if` au lieu d'après la boucle (comparaison : le panneau compte chaque but, le speaker annonce le score final une seule fois) ;
  - une `NameError` sur `score` quand personne ne marque (bug rare, environ 1 match sur 60). Je l'ai provoqué en mettant `0` à la place de `0.05`, puis corrigé avec `score = "0 - 0"` avant la boucle.
- Énigme résolue : le tireur qui marquait dès la minute 1 venait de la ligne `tireur = equipe_a.choisir_tireur()` plus haut. En Python, `if` et `for` ne créent pas de « boîte » pour les variables (seules les fonctions en créent).
- Questions de vérification réussies : `range(91, 121)` pour les prolongations, et un `print` placé dans le `for` s'affiche 90 fois. Il y a eu une confusion au départ, parce que j'avais supprimé `score = "0 - 0"` sans le dire.
- **Deuxième partie, `while`** (comparaison : « tu restes tant que tu n'as pas marqué »). Exercice avec Palmer (10 en tir), qui était l'ancien bonus de la notion 2. Étapes : `while tentative_tir < 0` (la boucle ne tournait jamais, `NameError`), puis `< 10` (il tirait encore après avoir marqué), puis `while but_marque == False` et enfin `while not but_marque:`. Le `+= 1` est passé du `else` (seuls les ratés étaient comptés) au niveau de la boucle.
- Résultats : environ 10 tirs en moyenne (logique avec 10 %). Avec un tir à 0, la boucle est infinie, et je l'ai arrêtée avec Ctrl + C.
- Questions de vérification réussies : `random() < 0` n'est jamais vrai, et pour les tirs au but on prend `for` pour les 5 tirs et `while` pour la mort subite (le pourquoi a été donné après relance).

### Git (en avance sur l'étape 4)
- J'ai fait mes premiers commits et push depuis VS Code. Les derniers s'appellent « Ajout des modif » et « ajout » (10 décembre).
- Problème rencontré : le commit semblait « lent ». En fait, Git attendait le message dans l'onglet `COMMIT_EDITMSG`. Il faut écrire le message sur la ligne 1, **sans `#`**, enregistrer puis fermer l'onglet.
- Les notions Git (commit, push, pull, historique) restent à expliquer proprement à l'étape 4.

---

## 3. Comment on travaille (ce qui marche bien avec moi)

- **Les tableaux « tour par tour »** pour dérouler une boucle m'aident beaucoup à comprendre.
- **Les comparaisons avec le foot** (le kiné qui passe voir chaque joueur, l'arbitre qui siffle la fin, la fiche joueur vierge pour une classe, la feuille de match, le chrono de l'arbitre, le panneau d'affichage et le speaker…).
- **Tester moi-même** une hypothèse (modifier, lancer, observer, remettre) marche mieux que de lire une explication. Ça marche aussi pour **provoquer un bug rare** (forcer une valeur à 0).
- **Avancer par petites étapes** (A, B, C) en lançant le fichier après chacune.
- **Des indices de plus en plus précis.** Quand je bloque plusieurs fois sur l'indentation, un « squelette » en français avec le nombre d'espaces par ligne m'aide.
- **Réponses courtes quand je pose une question simple.** Quand je demande juste « est-ce que le début est bon ? », il faut répondre oui ou non avec l'essentiel, et ne pas lister tout ce qui manque (je sais que le code n'est pas fini).
- Je ne vois pas toujours la sortie du terminal dans le chat : Claude lit `joueur.py` et le lance lui-même avec `python joueur.py` pour voir le résultat. **Il faut relire le fichier à chaque fois**, parce que je modifie parfois des lignes sans le dire.

## 4. Mes tendances à surveiller

- **L'indentation** : c'est mon erreur la plus fréquente (mauvais nombre d'espaces, `return` au mauvais niveau, code d'utilisation placé dans la classe, `if` imbriqué au mauvais niveau, 2 ou 7 espaces au lieu de 4 ou 8).
- **Le bon endroit pour une ligne** : dans la boucle, dans un `if` ou après la boucle ? Je dois me demander combien de fois la ligne doit s'exécuter (à chaque tour, seulement dans un cas, ou une seule fois à la fin).
- **Une variable créée dans un `if`** : penser à lui donner une valeur de départ avant la boucle.
- **Les variables en double** (`nb_de_buts = comptage_buts`, `nb_tentative = tentative_tir`) : j'ai tendance à recopier une valeur dans une nouvelle variable alors qu'on peut utiliser l'originale.
- **Classe, objet et liste** : je confonds parfois à qui appartient une méthode (`equipe_a.niveau_joueur()`, `equipe_a.joueurs.nom`).
- **Variable ou appel de fonction** : bien vérifier que je sais si une ligne refait une action ou relit un résultat déjà rangé.
- **Je réponds souvent « quoi » sans « pourquoi »** aux questions de vérification. Il faut me redemander l'explication (c'est encore arrivé à la notion 3).
- **Je saute parfois des points de la consigne** ou j'oublie de tester ce que je viens d'écrire.
- **Les suggestions automatiques** de VS Code et le bouton ✨ : penser à écrire mon code et mes messages de commit moi-même.

---

## 5. Pour reprendre sur un autre PC

1. Sur l'ancien PC : vérifier que tout est committé et envoyé sur GitHub (`git status` doit dire « nothing to commit », puis `git push`).
2. Sur le nouveau PC : installer Python (au moins 3.12), VS Code et Git.
3. Récupérer le projet : `git clone https://github.com/Timo91080/mon-club-foot.git`. Si le projet est déjà sur le PC, un `git pull` dans le dossier suffit.
4. Ouvrir le dossier `mon-club-foot` dans VS Code, lancer Claude Code et lui dire :
   > « Lis Claude.md, PROGRESSION.md et HISTORIQUE.md, puis fais-moi un rappel de là où on en était. »

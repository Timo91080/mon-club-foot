# Ma progression

## Plan choisi : le parcours accéléré vers FastAPI (décidé le 14 décembre)

**Objectif :** à la fin de la semaine (vers le 20 décembre), **comprendre** tout ce qu'il faut pour lire et faire une API FastAPI simple avec mon club. L'autonomie viendra avec le temps. Ce parcours **remplace l'ordre des étapes 4 à 7** du plan de `Claude.md`. Le rythme visé est d'environ une séance par jour.

| Séance | Contenu | État |
|---|---|---|
| 1 | Finir la notion 4 en version courte (les blessés ne tirent pas, résultat du match) | ✅ 15 décembre |
| 2 | Les dictionnaires (indispensables pour le JSON) | ✅ 16 décembre |
| 3 | Plusieurs fichiers et `import` entre eux, `pip` et l'environnement virtuel | ✅ partie A le 16 décembre, partie B les 17 et 18 décembre |
| 4 | Les annotations de type (`numero: int`, `-> dict`) | ✅ 18 décembre |
| 5 | Le web en bref (route, GET/POST, JSON), puis premier FastAPI : `GET /joueurs` | ✅ 21 décembre |
| 6 | Pydantic et `POST` : créer un joueur, lancer un match depuis le navigateur | ⏭️ prochaine |

Mis de côté pour plus tard : SQLite (les données restent en mémoire), le mercato, les tests et le calendrier complet du championnat.
Ce que j'accepte : en allant plus vite, je pratique moins. Je comprendrai, mais je serai moins à l'aise pour écrire seul.

## Où j'en suis

**Parcours accéléré : les séances 1 à 5 sont faites. La prochaine est la séance 6 (Pydantic et `POST`), la dernière du parcours.**

### Séance 5 : le web en bref, puis mon premier FastAPI (21 décembre) ✅

- **Partie A, le web** (comparaison : le guichet du stade) : client et serveur, requête et réponse, l'adresse `http://127.0.0.1:8000/joueurs/7` (mon PC, le port, la route), GET et POST, les codes 200, 404, 422 et 500, et le JSON.
- **Préparation** : création de `donnees.py`, qui contient la création des joueurs et des deux équipes, sans `print`. Il importe `Joueur` et `Equipe`. `main.py` fait maintenant `from donnees import equipe_a, equipe_b` et a perdu ses imports de `Joueur` et `Equipe`. Le championnat marche comme avant.
  - ✅ Question réussie : un `print` dans `donnees.py` s'afficherait à chaque fois qu'un fichier l'importe (importer, c'est exécuter). C'est pour ça que l'API n'importe pas `main.py`, qui lance le championnat.
- **Partie B, `api.py`** : `app = FastAPI()`, puis 3 routes : `GET /` (accueil, renvoie encore `{}`), `GET /psg` (`equipe_a.en_dict()`) et `GET /joueurs/{numero}` (`equipe_a.joueurs[numero].en_dict()`). Lancé avec `fastapi dev api.py`.
- Erreurs en route, toutes corrigées :
  - une liste `psg` de dicts recopiée à la main, alors que `equipe_a` existait déjà, et `psg[nom]` avec un `str` (on ne lit une liste qu'avec un numéro) ;
  - un paramètre `nom: str` sur `/psg`, alors que la route n'a pas de case `{...}` ;
  - `from equipe import en_dict` : une méthode ne s'importe pas, elle voyage avec l'objet ;
  - `Joueur[numero]` : `Joueur` est la classe (le moule), pas la liste des joueurs ;
  - `.en_dict` sans parenthèses (on renvoyait la méthode, pas le dict) ;
  - `{"bienvenue"}`, qui est un **set**, pas un dict (il manque la clé). J'ai remis `{}` en attendant.
- Tests dans le navigateur : `/joueurs/0` → 200 (Doué), `/joueurs/abc` → 422 (`int_parsing`, `loc: ["path", "numero"]`), `/joueurs/50` → 500 (`IndexError` dans le terminal), et `/docs`, la documentation générée toute seule.
- ✅ Questions réussies : pour `/joueurs/abc`, la fonction n'est pas appelée (422 = la faute du supporter, 500 = la faute du guichetier). `/joueurs/7` donne Kanté, et `/joueurs/8` donne 500, parce que l'index est hors de la liste.
- J'ai eu du mal à comprendre à quoi sert `numero`. Ce qui m'a débloqué : sans lui, il faudrait une route par joueur. C'est **l'index** dans la liste (l'ordre d'ajout), pas le numéro de maillot, et c'est le supporter qui le donne dans l'adresse.

### Séance 4 : les annotations de type (18 décembre) ✅

- Toutes les méthodes de `joueur.py`, `equipe.py` et `match.py` sont annotées : les paramètres de `__init__` (`nom: str`, `age: int`, `taille: float`, `blesse: bool`…), `-> None`, `-> float`, `-> bool`, `-> str`, `-> dict`, `self.joueurs: list[Joueur] = []`, `choisir_tireur(self) -> Joueur`, `occasion(self, minute: int, equipe: Equipe) -> None` et `resultat(self) -> Equipe | None`. `equipe.py` importe maintenant `Joueur`, et `match.py` importe `Equipe`, toujours dans un seul sens.
- Erreurs en route : `en_dict -> None` (elle renvoie un `dict`), `self.joueurs = list[Joueur] = []` (`=` au lieu de `:`, d'où `TypeError: 'type' object does not support item assignment`), `jouer -> bool` (pas de `return`, donc `None`) et `equipe_a: str` (c'est un objet `Equipe`, pas un texte). Le programme marchait même avec ces annotations fausses.
- Expérience : `Joueur("Test", "Attaquant", "vingt", ...)` ne fait pas planter Python. Avec le mode `basic` de VS Code (Type Checking Mode), la ligne est soulignée en rouge (`Literal['vingt'] is not assignable to int`). `note_generale` est maintenant en jaune dans la boucle de `force_equipe`, ce qui veut dire que VS Code sait que `joueur` est un `Joueur`.
- ✅ Question réussie : FastAPI refusera `/joueurs/abc`, parce que lui vérifie les annotations, contrairement à Python.

### Séance 3, partie B : `pip` et l'environnement virtuel (17 et 18 décembre) ✅

- `python -m venv .venv`, puis `.venv\Scripts\Activate.ps1` (le terminal affiche `(.venv)`). On vérifie avec `pip --version`, dont le chemin contient `.venv`.
- `pip install "fastapi[standard]"` installe FastAPI 0.168.2 et 58 autres bibliothèques (`pydantic`, `starlette`, `uvicorn`…). Le `.venv` pèse 88 Mo (près de 5 900 fichiers).
- `pip freeze > requirements.txt` a d'abord créé un fichier en **UTF-16** (le piège de PowerShell 5). Il a été recréé en UTF-8 avec `pip freeze | Out-File -Encoding utf8 requirements.txt`.
- Dans VS Code, l'interpréteur `.venv` est sélectionné (`('.venv')` en bas à droite).
- ✅ Question réussie : on committe `requirements.txt` (4 Ko), mais pas `.venv` (88 Mo, propre à ce PC), parce que `.venv` se recrée à partir de `requirements.txt`.

### Séance 3, partie A : plusieurs fichiers (16 décembre) ✅

- Le projet est découpé en 4 fichiers. `joueur.py` contient la classe `Joueur`, `equipe.py` la classe `Equipe`, `match.py` la classe `Match` (chacun avec seulement `import random`). `main.py` fait `from joueur import Joueur`, `from equipe import Equipe`, `from match import Match` et `import json`, puis il crée les joueurs et les équipes, lance le mini-championnat et affiche le JSON. Les vieux exercices des étapes 0 à 2 sont encore en commentaire en haut de `joueur.py` : on peut les supprimer, ils restent dans l'historique Git.
- Problèmes corrigés en route :
  - un **import circulaire** : `joueur.py` importait `Equipe` et `Match`, qui importaient `Joueur` (`ImportError: cannot import name 'Equipe'`) ;
  - les joueurs créés dans `joueur.py` (`NameError: name 'doue' is not defined` dans `main.py`) ;
  - `from pytest import Class` et `import pytest` ajoutés par une suggestion de VS Code ;
  - `equipe_a` créée deux fois ;
  - une ligne indentée par erreur.
- Je me suis retrouvé coincé dans le Python interactif (`>>>`) après un Shift + Entrée. On en sort avec `exit()`.
- `if __name__ == "__main__":` testé avec `print("Test du staff")` dans `equipe.py`. Avec le `if`, il ne s'affiche qu'avec `python equipe.py`. Sans le `if`, il s'affiche aussi avec `main.py`, tout en haut de 190 lignes (je ne l'avais pas vu au début).
- ✅ Question réussie : il s'affiche en premier parce que la première ligne de `main.py` importe `equipe`, et importer un fichier l'exécute en entier.

### Séance 2 : les dictionnaires (16 décembre) ✅

- **Partie A, un mini-championnat** : `points = {equipe_a.nom: 0, equipe_b.nom: 0}`, puis 10 matchs dans `for _ in range(10):` avec un **nouveau** `Match` à chaque tour. On fait `points[gagnant.nom] += 3`, ou `+= 1` pour chaque équipe en cas de nul, puis on affiche le classement avec `for nom, pts in points.items():`. Ça a marché du premier coup.
  - Astuce de vérification : une victoire distribue 3 points et un nul 2, donc sur 10 matchs le total est entre 20 et 30.
  - ✅ Question réussie : avec un seul `Match` créé avant la boucle, les scores s'additionneraient d'un match à l'autre (`self.score_a = 0` n'est exécuté qu'une fois, dans `__init__`).
- **Partie B, la fiche d'un objet en dictionnaire** : `Joueur.en_dict()` (tous les attributs, plus `note_generale()` et `niveau_joueur()`), et `Equipe.en_dict()` avec `"joueurs": [joueur.en_dict() for joueur in self.joueurs]`. Affichage avec `json.dumps(..., indent=2, ensure_ascii=False)`.
  - Oublis corrigés : la note et le niveau manquaient (un point de la consigne sauté), `equipe_b.en_dict()` était appelé sans être affiché (la valeur était perdue, le même piège que `resultat()` la veille), et `import json` était en bas du fichier.
  - ✅ Question réussie : en Python, les guillemets sont simples, en JSON doubles. `True` devient `true` (et `None` devient `null`).

### Étape 3 : le match (terminée le 15 décembre)

(conditions, boucles, module `random`)

- ✅ Notion 1 terminée : les conditions (`if` / `elif` / `else`).
  - ✅ Points 1 et 2 de l'exercice : `force_equipe` avec une clause de garde, et la méthode `niveau_joueur`.
  - ✅ Point 3 : la méthode `peut_jouer`, écrite d'abord avec un `if`, puis simplifiée en `return not self.blesse`.
  - ✅ Point 4 : la boucle affiche le nom, le niveau et « peut jouer » pour chaque joueur. Les trois niveaux sont testés (Kanté en `"Star"`), et Doué est bien le seul à afficher `False`.
  - ✅ Questions de vérification réussies (l'ordre des `elif`, après un indice, et la traduction de `if not self.joueurs:`).
  - Nettoyage facultatif : trois retraits ne sont pas des multiples de 4 espaces (les `return` de `note_generale`, de `niveau_joueur` et de la clause de garde de `force_equipe`).
- ✅ Notion 2 terminée : `import` et le module `random` (`randint`, `random`, `choice`).
  - `import random` en haut du fichier, `tirer` en une ligne (`return random.random() < (self.tir / 100)`), `choisir_tireur` en une ligne (`return random.choice(self.joueurs)`).
  - Test en bas du fichier : `tireur = equipe_a.choisir_tireur()`, puis le nom et le tir dans un seul `print`. J'ai bloqué dessus, et la solution m'a été donnée et expliquée. J'ai ensuite supprimé moi-même un appel `tireur.tirer()` inutile (un tir dans le vide).
  - Question de vérification réussie, avec un coup de pouce : 2 tirages au hasard (`choice` dans `choisir_tireur`, puis `random()` dans `tirer`), alors que relire `tireur.nom` n'en fait aucun.
  - Le bonus (un joueur à 10 en tir qui tire plusieurs fois) a été laissé de côté. Il deviendra facile avec les boucles de la notion 3.
- ✅ Notion 3 terminée (10 décembre) : les boucles sur un nombre de tours.
  - Première partie : `for` + `range`. Exercice : jouer les 90 minutes d'un match de `equipe_a`, avec un score final.
    - ✅ Exercice réussi : boucle `for minute in range(1, 91)`, occasion à 5 % (`random.random() < 0.05`), tireur + tir + compteur de buts, score final affiché après la boucle.
    - Bugs corrigés en route : le 2e `if` n'était pas dans le 1er (un tir à chaque minute, environ 80 buts), le score était seulement rangé et jamais affiché, puis une `NameError` sur `score` quand personne ne marque (corrigée en créant `score = "0 - 0"` avant la boucle).
    - ✅ Questions de vérification réussies : `range(91, 121)` pour les prolongations (la fin est exclue), et un `print` à 4 espaces dans le `for` s'affiche 90 fois. Il y a eu une confusion au départ, parce que j'avais supprimé `score = "0 - 0"` sans le dire.
  - ✅ Deuxième partie : `while`. Exercice : un joueur à 10 en tir frappe jusqu'à ce qu'il marque, en comptant ses tentatives (c'est l'ancien bonus de la notion 2), puis l'expérience de la boucle infinie avec un tir à 0.
    - ✅ Exercice réussi avec Palmer : `but_marque = False` avant la boucle, `while not but_marque:`, `but_marque = True` dans la branche du but, et `tentative_tir += 1` à chaque tour (dans le `while`, en dehors du `if`/`else`).
    - ✅ Il faut environ 10 tirs en moyenne (logique avec 10 % de réussite). Avec un tir à 0, la boucle tourne à l'infini, et je l'ai arrêtée avec Ctrl + C.
    - ✅ Questions de vérification réussies : avec un tir à 0, `random.random() < 0` n'est jamais vrai, donc la boucle est infinie. Pour les tirs au but, `for` pour les 5 tirs (nombre connu) et `while` pour la mort subite (« tant qu'on n'a pas le résultat »). Le pourquoi a été donné après relance.
- 🔄 Notion 4 en cours (commencée le 14 décembre) : la classe `Match`.
  - Partie 1 : attribut (`self.`) ou variable locale. Exercice : la classe `Match` avec deux équipes, leurs scores et une méthode `jouer()` pour les 90 minutes.
    - ✅ Étape 0 réussie : les équipes et les scores sont des attributs (on les garde après le match), `minute` et `tireur` sont des variables locales (oubliées après).
    - ✅ Exercice réussi : `Match(equipe_a, equipe_b)` avec `self.score_a` et `self.score_b`, et `jouer()` qui fait 90 minutes avec une occasion à 5 % pour chaque équipe. Le score est affiché depuis l'extérieur avec `match.score_a` et `match.score_b`.
    - Bugs corrigés en route : `_init__` (un seul `_` au début), `def jouer` placé dans `__init__`, une `IndentationError: unexpected indent`, puis une `AttributeError` sur `match.score_final` (variable locale, sans `self.`).
    - ✅ Questions réussies : les deux « Score final » identiques (dedans et dehors) prouvent que le score est gardé après le match. Entre les deux blocs d'occasion, seuls `equipe_a` / `equipe_b` et `score_a` / `score_b` changent.
  - ✅ Partie 2 : ne pas se répéter. Exercice : une méthode `occasion(self, equipe, minute)` appelée deux fois par minute avec `self.occasion(...)`, et le score final avec les noms des équipes dans un seul f-string.
    - ✅ `occasion(self, minute, equipe)` écrite à ma façon : c'est elle qui met le score à jour, avec `if equipe is self.equipe_a:`. `jouer()` passe de 10 lignes copiées-collées à 2 appels. Les messages de but affichent le nom de l'équipe (`equipe.nom`).
    - Score final avec les noms : j'ai d'abord écrit les noms à la main dans le f-string (« Équipe A », puis « PSG »). J'étais fatigué, la solution m'a été donnée : `print(f"{match.equipe_a.nom} {match.score_a} - {match.score_b} {match.equipe_b.nom}")`.
  - ✅ Partie 3 (séance 1 du parcours accéléré, 15 décembre) : les blessés et le résultat.
    - `choisir_tireur` ne pioche que parmi les joueurs aptes. D'abord en version boucle (liste vide, `append`, puis `random.choice` après la boucle), puis en compréhension de liste : `[joueur for joueur in self.joueurs if joueur.peut_jouer()]`. Sur 10 matchs, Doué ne marque plus jamais, et 11 buteurs différents marquent.
    - Bugs en route : un `not` à l'envers (on gardait les blessés), un `return` dans la boucle (toujours le premier joueur apte : seuls Mbappé et Kane marquaient), `liste = joueur` au lieu de `liste.append(joueur)`, et un `return` oublié (`AttributeError: 'NoneType' object has no attribute 'nom'`).
    - `resultat()` renvoie l'objet `Equipe` gagnant, ou `None` pour un nul (mon choix, valable). D'abord avec des `print` dans la méthode et deux types de retour différents, puis corrigée. En bas du fichier : `gagnant = match.resultat()`, puis `if gagnant:` pour afficher le nom ou « match nul ».
    - ✅ Question de vérification réussie (avec une relance sur les deux pièges) : `[j.nom for j in equipe_a.joueurs if j.tir > 90]` donne une liste de **noms** (des `str`), `['Messi', 'Ronaldo', 'Haaland', 'Kante']`, sans Mbappé, parce que 90 n'est pas strictement supérieur à 90.
- ✅ **Étape 3 terminée** (le match) le 15 décembre.
- L'état détaillé est dans [HISTORIQUE.md](HISTORIQUE.md).

### Étapes terminées

- ✅ Étape 2, les équipes : listes, boucle `for`, accumulateur, `enumerate`, classe `Equipe` qui contient des `Joueur` (méthodes `ajouter_joueur` et `force_equipe`, dans `joueur.py`). Le bonus `afficher_compo` n'a pas été fait.
- ✅ Étape 1, les joueurs : variables et types, fonctions, classe `Joueur` avec `__init__`, `self` et la méthode `note_generale` (fichier `joueur.py`).
- ✅ Étape 0, mise en route : sur l'ancien PC, `python` lançait la 3.12.6 et `py` la 3.13.2. Sur le PC actuel, `python` lance la 3.14.5. On utilise toujours `python`. Premier script `bonjour.py` lancé.

## Notions apprises

- **Lancer un script** : `python fichier.py` demande à l'interpréteur d'exécuter le fichier de haut en bas, sans compilation et sans `main()` obligatoire.
- **`print()`** : affiche une ou plusieurs valeurs. Quand on en passe plusieurs, séparées par des virgules, elles s'affichent avec un espace entre elles.
- **Commentaires** : une ligne qui commence par `#` est ignorée par Python. Par convention (PEP 8), on met un espace après le `#`.
- **Texte et nombre** : `"1970"` est du texte (`str`), alors que `1970` est un nombre entier (`int`).
- **Variables** : on ne déclare pas le type, Python le devine à partir de la valeur (typage dynamique). Les noms s'écrivent en `snake_case`.
- **Types de base** : `int`, `float` (avec un point), `str`, `bool` (`True`/`False`, avec majuscule). `type(x)` donne le type d'une valeur.
- **Division** : `/` renvoie toujours un `float` ; `//` fait une division entière.
- **Fonctions** : `def nom(params):`, puis le contenu indenté de 4 espaces. `return` renvoie le résultat à l'appelant. Sous le `def`, une docstring `"""..."""` explique ce que fait la fonction.
- **`return` ou `print`** : `print` affiche une valeur qui est ensuite perdue. `return` renvoie une valeur qu'on peut ranger dans une variable (`note = calculer(...)`).
- **Variables locales** : une variable créée dans une fonction n'existe pas en dehors.
- **Sans `return`** : une fonction qui n'a pas de `return` renvoie `None` (« rien »).
- **Docstring** : une phrase entre `"""..."""` sous le `def` qui décrit ce que fait la fonction. Python la garde : on la retrouve avec `help()` ou au survol dans VS Code.
- **Classe et instance** : une classe (`Joueur`, en CamelCase) est le modèle. Une instance (`doue`) est un objet réel créé à partir de ce modèle, avec ses propres valeurs. On crée une instance sans `new` : `doue = Joueur(...)`.
- **`__init__`** : cette méthode est lancée automatiquement à la création de l'instance. Elle range les infos dans des attributs avec `self.nom = nom`.
- **`self`** : c'est l'instance elle-même. `doue.note_generale()` revient à écrire `Joueur.note_generale(doue)`, donc `self` vaut `doue`. Il est écrit dans le `def`, mais on ne le passe jamais soi-même.
- **Méthode** : c'est une fonction définie dans une classe. Elle accède aux attributs avec `self.xxx`.
- **Listes** : `[a, b, c]`, sans taille fixe, elles peuvent contenir des objets. On compte à partir de 0, et `liste[-1]` donne le dernier élément. `len(liste)` donne la taille, `liste.append(x)` ajoute à la fin, `x in liste` teste la présence. Un index trop grand provoque une `IndexError`.
- **Index puis attribut** : on peut enchaîner, par exemple `titulaires[0].nom` ou `titulaires[2].note_generale()`.
- **Une liste contient les objets eux-mêmes, pas des copies** : `titulaires[0]` et `doue` sont deux noms pour le même objet (même adresse mémoire). Modifier l'un, c'est modifier l'autre.
- **Boucle `for`** : `for joueur in titulaires:` parcourt directement les éléments, sans index à gérer. La ligne se termine par `:` et le contenu est indenté. Par convention, la liste est au pluriel et la variable de boucle au singulier.
- **`+=`** : `total += x` revient à `total = total + x`. Il n'y a pas de `++` en Python.
- **Accumulateur** : on crée la variable à 0 **avant** la boucle, on additionne **dans** la boucle, puis on divise **une seule fois après**, par `len()`. Si on remet la variable à 0 dans la boucle, elle est effacée à chaque tour et il ne reste que la dernière valeur.
- **Dans ou après la boucle** : ce qui est dans la boucle se répète pour chaque élément, ce qui est après n'est exécuté qu'une fois. Un calcul final placé dans la boucle peut donner le même résultat à la fin, mais il est refait inutilement à chaque tour.
- **`enumerate(liste, start=1)`** : donne à chaque tour la position et l'élément. C'est la façon pythonique d'avoir un numéro.
- **`SyntaxError`** : Python relit tout le fichier avant de l'exécuter, donc rien ne s'affiche. Une `NameError`, elle, survient pendant l'exécution, après les premiers affichages.
- **Afficher un objet** : sans indication, `print(joueur)` affiche `<__main__.Joueur object at 0x...>`, c'est-à-dire la classe et l'adresse mémoire.
- **Composition** : un objet peut contenir d'autres objets. Ici, `Equipe` a un attribut `self.joueurs = []` (créé vide dans `__init__`) qui contient des `Joueur`.
- **Appeler une méthode** : `objet.methode(argument)`, par exemple `equipe_a.ajouter_joueur(doue)`. Écrire `ajouter_joueur = ...` crée seulement une variable. Appeler une méthode sans objet devant le point provoque `missing 1 required positional argument: 'self'`.
- **Un même objet dans deux équipes** : si `doue` est dans `equipe_a` et dans `equipe_b`, modifier `doue` change la force des deux. Pour un transfert, il faudra le retirer d'une équipe avant de l'ajouter à l'autre.
- **Objet sans nom de variable** : `equipe.ajouter_joueur(Joueur(...))` fonctionne, mais on ne peut ensuite retrouver ce joueur que par sa position dans la liste.
- **L'éditeur et le typage dynamique** : VS Code ne peut pas deviner ce que contiendra une liste vide. Dans `for joueur in self.joueurs`, il ne reconnaît donc pas `note_generale` (pas de couleur jaune), mais le code marche. Les annotations de type (`list[Joueur]`) sont à voir plus tard.
- **Conditions** : `if` / `elif` / `else`, avec `:` et un bloc indenté. On écrit `==` pour comparer (et `=` pour ranger une valeur), et `and` / `or` / `not` en toutes lettres. On peut enchaîner les comparaisons : `0 <= x < 45`. Les tests sont faits dans l'ordre et Python s'arrête au premier qui est vrai. Un `elif` « sait » donc que les tests du dessus ont échoué.
- **Faux implicite** : une liste vide, `0` et `""` comptent comme faux. `if not liste:` veut dire « si la liste est vide ».
- **Clause de garde** : on traite le cas particulier tout en haut de la méthode (`if not self.joueurs: return 0`), et le reste du code suppose que tout est normal.
- **`return` arrête la méthode immédiatement**, même au milieu d'une boucle. Placé après la boucle, il donne le résultat une fois que tout est traité. Placé dans la boucle sous un `if`, il sert à s'arrêter dès qu'on a trouvé ce qu'on cherche.
- **Renvoyer directement un booléen** : au lieu de `if self.blesse: return False else: return True`, on écrit `return not self.blesse`. Une condition est déjà `True` ou `False`, pas besoin d'un `if` pour la renvoyer.
- **`import` et modules** : `import random` (tout en haut du fichier) donne accès à une boîte à outils de la bibliothèque standard. On appelle ses fonctions avec un point : `random.randint(1, 6)`. Il ne faut jamais nommer un de ses fichiers `random.py`.
- **Les fonctions de `random`** : `randint(a, b)` donne un entier avec **les deux bornes incluses**, `random()` un `float` entre 0 et 1 (sans argument !), et `choice(liste)` un élément au hasard. `random.random() < 0.3` est vrai 30 % du temps.
- **Mettre sur la même échelle** : pour comparer une stat sur 100 avec un tirage entre 0 et 1, on divise la stat par 100.
- **Le contenu d'une méthode n'est lu qu'à l'appel** : une erreur dans une méthode jamais appelée ne se voit pas.
- **Le hasard se cache dans les méthodes** : pour savoir si une ligne fait un tirage, on regarde si elle **appelle** (avec des parenthèses) une méthode qui utilise `random` à l'intérieur. Chaque appel à `tirer()` est un nouveau tir.
- **Chaîne de points** : elle se lit de gauche à droite, et chaque morceau donne un nouvel objet. `equipe.choisir_tireur()` donne un `Joueur`, `.nom` donne un `str`. Une fois qu'on a le nom, on n'a plus le joueur.
- **Déboguer avec `print`** : un `print` temporaire dans une boucle permet de voir chaque tour.
- **`AttributeError`** : on demande à un objet quelque chose qu'il n'a pas (`'list' object has no attribute 'nom'`). Une méthode n'existe que dans la classe où elle est écrite.
- **`ZeroDivisionError`** : diviser par 0 fait planter le programme, par exemple avec une équipe sans joueur. On s'en protégera avec les conditions.
- **Indentation = syntaxe** : Python impose l'indentation. Les autres règles de la PEP 8 ne sont que des conventions, à respecter soi-même.
- **`for` + `range`** : en Python, `for` parcourt toujours une suite. `range(1, 91)` fabrique les nombres de 1 à 90 : **la fin est exclue** (contrairement à `random.randint`, qui inclut ses deux bornes). Un 3e argument donne le pas : `range(0, 91, 15)`.
- **`_`** : nom de variable de boucle quand on n'utilise pas le numéro (`for _ in range(3):`).
- **f-string** : `f"{comptage_buts} - 0"` remplace chaque `{...}` par sa valeur. Le texte est fabriqué au moment où la ligne s'exécute, puis il ne bouge plus (c'est une photo, pas un écran en direct).
- **Variable créée dans un `if`** : si le `if` n'est jamais vrai, la variable n'existe pas, et l'utiliser plus loin donne une `NameError`. On la crée avec une valeur de départ **avant** la boucle, comme un accumulateur.
- **`if` et `for` ne créent pas de « boîte » pour les variables** (propre à Python) : une variable créée dans un `if` ou un `for` reste utilisable après, si la ligne a été exécutée. Seules les fonctions ont leurs variables locales. C'est pour ça que le `tireur` de la ligne 176 était encore utilisable dans la boucle du match.
- **`while condition:`** : répète le bloc **tant que** la condition est vraie, et la revérifie avant chaque tour. On l'utilise quand on ne connaît pas le nombre de tours à l'avance (`for` + `range` quand on le connaît). Il n'y a pas de parenthèses autour de la condition, et pas de `do ... while` en Python.
- **La règle d'or du `while`** : la variable de la condition doit exister **avant** la boucle et **changer dans** la boucle. Sinon, la boucle ne démarre jamais (condition fausse dès le départ) ou ne s'arrête jamais (boucle infinie).
- **Boucle infinie et Ctrl + C** : dans le terminal, Ctrl + C arrête un programme bloqué (`KeyboardInterrupt`).
- **Un booléen dans une condition** : on écrit `while not but_marque:` et pas `while but_marque == False:`. Ça se lit comme une phrase : « tant que pas de but marqué ».
- **Attribut ou variable locale** (la feuille de match ou la tête de l'arbitre) : `self.score_a = 0` range la valeur dans l'objet, qui la garde après la méthode. `score_final = ...` sans `self.` est une variable locale, oubliée à la fin de la méthode. Par convention, tous les attributs sont créés dans `__init__` avec une valeur de départ.
- **Lire un attribut depuis l'extérieur** : `self.` devient le nom de la variable (`match.score_a`). Une méthode est une action, avec des parenthèses (`match.jouer()`). Un attribut se lit sans parenthèses.
- **`AttributeError: 'Match' object has no attribute 'score_final'`** : on demande à l'objet une case qu'il n'a pas, souvent parce qu'on a oublié le `self.` dans la méthode.
- **`IndentationError: unexpected indent`** : une ligne est plus décalée que la précédente alors qu'aucun `:` n'ouvre de bloc.
- **VS Code et l'indentation** : Tab et Shift + Tab décalent les lignes sélectionnées de 4 espaces. En bas à droite, `Col 13` veut dire 12 espaces devant.
- **DRY (*Don't Repeat Yourself*)** : quand deux blocs ne diffèrent que de quelques mots, on en fait une méthode avec un paramètre, et on l'appelle deux fois. Changer une règle ne se fait alors qu'à un seul endroit.
- **Appeler une autre méthode du même objet** : `self.occasion(minute, self.equipe_a)`. Dans une classe, l'ordre des méthodes n'a pas d'importance, puisque le contenu n'est lu qu'à l'appel.
- **`is`** : `equipe is self.equipe_a` veut dire « est-ce exactement le même objet ? ».
- **Chaîne de points dans un f-string** : `f"{match.equipe_a.nom}"` va du match à l'équipe, puis à son nom.
- **Compréhension de liste** : `[x for x in liste if condition]` construit une nouvelle liste filtrée en une ligne. Elle se lit « garde x, pour chaque x de la liste, si la condition ». Le premier morceau dit **ce qu'on garde** : `[j.nom for j in ...]` donne une liste de noms, pas de joueurs. C'est l'équivalent de : une liste vide, une boucle `for`, un `if`, puis `append`.
- **Filtrer puis tirer au sort** : on construit d'abord la liste complète des candidats (la boucle entière), et seulement **après**, on tire au sort dedans. Un `return` dans la boucle s'arrêterait au premier candidat.
- **`=` ou `append`** : `liste = joueur` remplace la liste par le joueur, alors que `liste.append(joueur)` l'ajoute dedans.
- **Renvoyer plutôt qu'afficher** : une méthode comme `resultat()` renvoie une valeur (`return`), et c'est l'appelant qui décide de l'afficher. C'est indispensable pour FastAPI, qui envoie au navigateur ce que la fonction renvoie. Une méthode renvoie toujours le même genre de valeur (ici, une `Equipe` ou `None`).
- **Valeur renvoyée perdue** : `match.resultat()` appelé seul, sans `variable = ...`, jette le résultat. Il faut le ranger : `gagnant = match.resultat()`.
- **`None`** : il veut dire « rien, pas de valeur », par exemple pas de gagnant. Il compte comme faux (`if gagnant:`), et on le teste explicitement avec `is None`.
- **`AttributeError: 'NoneType' object has no attribute 'nom'`** : la variable vaut `None`, souvent parce qu'une méthode n'a pas de `return`.
- **Dictionnaire** : `{"nom": "Messi", "tir": 92}` range les valeurs par **clé** (une étiquette), et pas par position. On lit avec `d["nom"]`, on modifie ou on ajoute avec `d["cle"] = valeur`, et on fait `d["cle"] += 3` pour un compteur. `"cle" in d` cherche parmi les clés.
- **`KeyError` et `.get()`** : `d["absente"]` plante, alors que `d.get("absente", defaut)` renvoie la valeur par défaut.
- **`.items()`** : `for cle, valeur in d.items():` donne la clé et la valeur à chaque tour.
- **Structures imbriquées** : un dictionnaire peut contenir des listes de dictionnaires (`stade["tribunes"][1]["nom"]`). C'est la structure du JSON.
- **Un dictionnaire ne contient que des valeurs** : pas de méthodes. Pour y mettre la note, on range le **résultat** de l'appel : `"note_generale": self.note_generale()`.
- **JSON** : c'est le format universel d'échange de données, et il s'écrit presque comme un dictionnaire Python. `json.dumps(d, indent=2, ensure_ascii=False)` transforme un dictionnaire en texte JSON. Différences : en JSON, les guillemets sont toujours doubles, et on écrit `true` / `false` / `null` au lieu de `True` / `False` / `None`. FastAPI fera cette conversion tout seul.
- **Module** : chaque fichier `.py` est un module. `from equipe import Equipe` va chercher la classe `Equipe` dans `equipe.py`, dans le même dossier. Un import n'apporte **que** les noms demandés : `from joueur import Joueur` n'apporte pas `doue`.
- **Importer, c'est exécuter** : à l'import, Python exécute tout le fichier, de haut en bas, y compris les `print` de test.
- **`if __name__ == "__main__":`** : le fichier lancé s'appelle `"__main__"`, et un fichier importé porte son nom (`"equipe"`). Le code placé dans ce `if` ne s'exécute que si on lance le fichier lui-même. C'est l'endroit pour les tests d'un module.
- **Chaque fichier importe ce qu'il utilise lui-même**, et les imports vont dans un seul sens (`main.py` → les classes). Une classe qui reçoit des objets déjà créés n'a pas besoin d'importer leur classe. Deux fichiers qui s'importent l'un l'autre font un **import circulaire** (`ImportError`).
- **`__pycache__`** : c'est un dossier créé par Python pour accélérer les imports. Il est ignoré par Git grâce au `.gitignore`.
- **Python interactif (`>>>`)** : chaque ligne y est exécutée tout de suite, sans connaître le projet. On y entre avec `python` seul ou avec Shift + Entrée dans VS Code, et on en sort avec `exit()`. `PS C:\...>` veut dire qu'on est dans PowerShell.
- **Annotations de type** : `def f(nom: str, age: int) -> bool:` indique les types des paramètres et du retour, `-> None` veut dire « ne renvoie rien », et pour un attribut on écrit `self.joueurs: list[Joueur] = []` (deux-points pour le type, `=` pour la valeur). On peut aussi écrire `list[Joueur]`, `dict`, ou `Equipe | None` (« une `Equipe` ou rien »). Le type d'un objet s'écrit avec le nom de sa **classe** (`Equipe`, avec une majuscule).
- **Python ignore les annotations à l'exécution** (l'étiquette sur le casier) : `age="vingt"` passe sans erreur. VS Code s'en sert pour l'autocomplétion et, en mode `basic`, pour souligner les erreurs avant de lancer le programme. FastAPI les vérifie vraiment, et refuse ce qui ne correspond pas.
- **Annoter demande parfois un import** : pour écrire `joueur: Joueur` dans `equipe.py`, il faut `from joueur import Joueur`.
- **`pip` et PyPI** : PyPI est le grand marché en ligne des bibliothèques Python, et `pip install nom` va chercher une bibliothèque et l'installe. Une bibliothèque vient avec ses dépendances, d'autres bibliothèques dont elle a besoin. `pip list` montre ce qui est installé.
- **L'environnement virtuel (`.venv`)** : un dossier propre au projet, avec son propre Python et ses propres bibliothèques, pour que les projets ne se gênent pas entre eux. On le crée avec `python -m venv .venv`, on l'active avec `.venv\Scripts\Activate.ps1` (`(.venv)` s'affiche) et on en sort avec `deactivate`. Il faut le réactiver dans chaque nouveau terminal, ou bien le sélectionner dans VS Code (Ctrl + Shift + P → `Python: Select Interpreter`).
- **`requirements.txt`** : `pip freeze` donne la liste des bibliothèques avec leur version exacte (`fastapi==0.168.2`). On la committe, alors que `.venv` reste dans le `.gitignore`. Sur un autre PC, `pip install -r requirements.txt` recrée le même environnement.
- **Le piège de l'encodage sous PowerShell 5** : `>` écrit en UTF-16, un format illisible sur GitHub. On utilise `| Out-File -Encoding utf8 fichier`. L'encodage, c'est la façon dont les lettres sont écrites en octets, et UTF-8 est le standard.
- **`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`** : cette commande autorise PowerShell à lancer les scripts locaux, comme `Activate.ps1`, pour mon compte uniquement.
- **Commandes utiles** : `python -m module` lance un outil Python, `python -c "code"` lance un petit bout de code sans fichier, et `cls` (ou `clear`) efface le terminal.
- **Les `import` en haut du fichier** : c'est la convention, on regroupe `import random` et `import json` tout en haut.
- **Provoquer un bug rare** : pour tester un cas qui arrive rarement (0 but), on force temporairement la valeur (`0` au lieu de `0.05`).
- **Lire un traceback** : on le lit de bas en haut. La dernière ligne donne le type d'erreur (`NameError` = nom inconnu), les lignes au-dessus donnent le numéro de la ligne fautive.
- **Le web** (le guichet du stade) : le **client** (le navigateur) envoie une **requête** au **serveur** (mon programme FastAPI), qui renvoie une **réponse**, en JSON pour une API. Une **API** est un guichet pour les programmes : elle renvoie des données, pas une jolie page.
- **Une adresse** : dans `http://127.0.0.1:8000/joueurs/7`, `127.0.0.1` veut dire « mon propre PC », `8000` est le **port** (le numéro du guichet) et `/joueurs/7` est la **route** (ce qu'on demande).
- **GET et POST** : GET veut dire « donne-moi » (lire), c'est ce que fait le navigateur quand on tape une adresse. POST veut dire « voici quelque chose, enregistre-le » (créer).
- **Les codes de statut** : 200 = OK, 404 = ça n'existe pas, 422 = demande mal remplie (la faute du client), 500 = le code du serveur a planté (la faute du serveur).
- **Un fichier de données séparé** : `donnees.py` prépare les objets sans rien afficher ni lancer, pour que `main.py` et `api.py` puissent les importer sans effets indésirables.
- **FastAPI** : `app = FastAPI()` crée le guichet. On renvoie un simple `dict`, et FastAPI le transforme lui-même en JSON (plus besoin de `json.dumps`).
- **Le décorateur `@app.get("/route")`** : placé juste au-dessus d'une fonction, il l'**inscrit** au guichet pour cette adresse. Je n'appelle jamais la fonction moi-même : FastAPI l'appelle quand une requête arrive.
- **Le paramètre de chemin** : `@app.get("/joueurs/{numero}")` avec `def lire_numero(numero: int)`. La case `{numero}` reçoit ce que le client tape dans l'adresse, et FastAPI la passe au paramètre **du même nom**, convertie grâce à l'annotation. Une seule fonction sert alors pour tous les joueurs.
- **FastAPI vérifie les annotations** : avec `numero: int`, `/joueurs/abc` est refusé avec un 422 **avant** d'appeler la fonction. La réponse dit quoi (`int_parsing`), où (`loc: ["path", "numero"]`) et ce qu'on a envoyé (`input`).
- **`fastapi dev api.py`** : lance le serveur en mode développement (il redémarre à chaque enregistrement). Le terminal reste occupé tant que le serveur tourne, et Ctrl + C l'arrête. `/docs` donne une documentation interactive générée toute seule à partir des routes et des annotations.
- **Une méthode ne s'importe pas** : on n'importe que ce qui est écrit au niveau du fichier (classes, fonctions, variables). Une méthode est rangée dans la classe et s'appelle sur un objet : `equipe_a.en_dict()`.
- **Méthode ou résultat** : `objet.methode` sans parenthèses, c'est la méthode elle-même (`() -> dict`). `objet.methode()` avec parenthèses, c'est son résultat (le `dict`).
- **Au démarrage du serveur, aucune route n'est exécutée** : Python lit `api.py` de haut en bas (imports, donc `donnees.py`, puis `app = FastAPI()`), et les décorateurs **inscrivent** les fonctions sans les appeler. Ensuite, le serveur attend. Chaque ligne du terminal, comme `"GET /joueurs/abc HTTP/1.1" 422`, correspond à **une requête reçue** : la méthode, la route, la version du protocole (`HTTP/1.1`, pas un code), puis le code de statut.
- **Dict ou set** : `{"cle": "valeur"}`, avec des paires, est un dict. `{"valeur"}`, avec des valeurs seules, est un **set** (un ensemble, sans ordre ni doublons).

## Points difficiles, à revoir

- **Pas d'accents dans les noms de variables.** Après correction de `blessé`, j'ai créé `défense` et `note_générale`. Les accents sont autorisés dans le texte entre guillemets, mais pas dans les noms.
- **Relire toute la consigne** : il me manquait le poste et la défense au premier essai.
- **Ordre dans le fichier** : il faut définir une fonction (`def`) avant de l'appeler, et créer une variable avant de l'utiliser, puisque Python lit de haut en bas.
- **Docstring** : je ne savais pas ce que c'était, la notion avait été présentée trop vite.
- **`IndentationError`** : toutes les lignes d'un même bloc doivent avoir exactement le même retrait (4 espaces).
- **`self`** : je l'ai compris avec l'équivalence `doue.note_generale()` = `Joueur.note_generale(doue)`. Ça vaut le coup de le revoir à l'étape 2.
- **Index du dernier élément** : comme on compte à partir de 0, je me suis trompé (12, puis 11, pour une liste de 11). Le dernier élément est à l'index `len(liste) - 1`, ou tout simplement `-1`.
- **Moyenne avec un accumulateur** : j'ai d'abord divisé dans la boucle (`/ 7`) **et** après, ce qui faisait deux divisions. Pour une moyenne, on additionne dans la boucle, puis on divise **une seule fois** après, par `len(liste)`.
- **Classe ou objet** : `__init__` remplit l'**objet** (`doue`), pas « la classe de Doué ». Il n'y a qu'une classe `Joueur`, et elle sert à créer tous les joueurs.
- **Indentation d'une classe** : les `def` des méthodes doivent être décalés de 4 espaces dans la classe, sinon ce sont des fonctions ordinaires, en dehors de la classe (`TypeError: Joueur() takes no arguments`).
- **Récupérer le résultat d'une fonction** : il faut le ranger dans une variable, et la variable locale de la fonction n'est pas visible dehors.
- **Suggestions automatiques de VS Code** : j'ai accepté une suggestion (avec `sum(... for ...)` et un `if/else` sur une ligne) que je ne comprenais pas, et d'autres lignes suggérées n'avaient aucun sens. Il vaut mieux les désactiver pendant l'apprentissage.
- **Les blocs et le `return`** : un `return` placé dans un `if` ou dans un `for` ne s'exécute que dans ce bloc. Dans un `for`, il arrête la méthode dès le premier tour. Pour placer une ligne, il faut se demander à quel bloc elle appartient : 8 espaces dans une méthode, 12 dans un `if` ou un `for`.
- **L'ordre des conditions** : j'ai d'abord répondu « Star » pour `if note >= 78` suivi de `elif note >= 85`, avec une note de 90. En fait, Python s'arrête au premier test vrai, donc il affiche « Titulaire » sans jamais lire le `elif`. Il faut mettre la condition la plus exigeante en premier.
- **Appeler deux fois une fonction au hasard** : `choisir_tireur()` dans deux `print` différents fait deux tirages au sort, donc peut-être deux joueurs différents. Pour utiliser le **même** résultat plusieurs fois, il faut le ranger dans une variable.
- **Ce que contient une variable** : elle reçoit le résultat **final** de tout ce qui est à droite du `=`. Avec `tireur = equipe.choisir_tireur().tirer()`, `tireur` contient `True` ou `False`, pas le joueur.
- **Variable ou appel** (c'est ce qui me bloquait vraiment) : je croyais qu'utiliser `tireur` deux fois referait le tirage au sort. Or `fonction()`, avec des parenthèses, refait l'action à chaque fois, tandis que `tireur`, sans parenthèses, relit juste ce qui est rangé dans la boîte. C'est comme relire la feuille de match : la pièce n'est pas relancée.
- **Les `if` imbriqués** : mon 2e `if` (« est-ce qu'il marque ? ») était au même niveau que le 1er (« y a-t-il une occasion ? ») au lieu d'être dedans. Résultat : un tir à chaque minute, environ 80 buts par match. Ce qui dépend d'une condition doit être décalé **sous** elle (4 → 8 → 12 espaces).
- **Compter ou annoncer** : compter un but se fait **dans** la boucle (à chaque but), annoncer le score final se fait **après** la boucle (une seule fois, à 0 espace). Ranger un texte dans une variable ne l'affiche pas : il faut un `print`.
- **La condition d'un `while`** : j'ai d'abord écrit `while tentative_tir < 0:` (faux dès le départ, donc la boucle ne tournait jamais), puis `< 10` (Palmer continuait de tirer après avoir marqué). La condition doit exprimer **la règle d'arrêt** (« tant qu'il n'a pas marqué »), pas un nombre de tours.
- **Compter au bon endroit** : mon `+= 1` était dans le `else`, donc il ne comptait que les ratés (« 0 tentatives » pour un but du premier coup). Pour compter **chaque** tour, il faut le mettre dans la boucle, mais en dehors du `if`/`else`.
- **Les cases d'un objet** : je pensais que `match.jouer` et `match.score_final` étaient des cases de la feuille de match. Les vraies cases sont les `self.xxx = ...` de `__init__` (`match.score_a`, `match.score_b`), et `jouer` est une action.
- **Méthode trop indentée** : `def jouer` placé dans `__init__` devient une fonction cachée dedans, pas une méthode. Tous les `def` d'une classe sont au même niveau (4 espaces).
- **Texte écrit en dur ou valeur de l'objet** : écrire `"PSG"` à la main dans un f-string marche pour un seul match, mais l'affichage ne suit pas si le nom change ou si les équipes sont inversées (match retour). Il faut demander le nom à l'objet : `{match.equipe_a.nom}`. Je n'ai pas vu le problème seul.
- **Appeler sans récupérer** (2 fois de suite : `match.resultat()` le 15, puis `equipe_b.en_dict()` le 16) : une méthode qui **renvoie** une valeur doit être rangée dans une variable ou affichée, sinon le résultat est perdu. Il faut se demander : « qui reçoit ce que la méthode renvoie ? »
- **Import circulaire et imports en trop** : j'ai mis des imports « au cas où » dans tous les fichiers (`joueur.py` importait `Equipe` et `Match`). Il faut se demander, pour chaque fichier, ce qu'il utilise vraiment.
- **Créer un objet puis appeler ses méthodes** : j'avais oublié de créer l'objet `Equipe`, et j'ai d'abord écrit le code d'utilisation **dans** la classe au lieu d'en dessous.
- **Classe, objet, liste et méthode** (encore, en séance 5) : j'ai essayé d'importer la méthode `en_dict` comme une fonction, puis j'ai écrit `Joueur[numero]` (la classe) au lieu de `equipe_a.joueurs[numero]` (la liste de l'objet). Il faut se demander : « où sont rangées les vraies données ? » Le chemin part toujours de l'objet : objet → attribut → index → méthode.
- **Recopier à la main des données qui existent déjà** : j'ai recréé une liste `psg` de dicts au lieu d'utiliser `equipe_a`, que j'avais pourtant importée. C'est la même tendance que le texte écrit en dur.
- **Les parenthèses d'appel** : `.en_dict` sans `()` renvoie la méthode, pas le dict.
- **À quoi sert un paramètre de route** : j'ai mis du temps à comprendre `numero`. C'est un paramètre normal, dont la valeur vient de l'adresse tapée par le client, et ici il sert d'index dans la liste.

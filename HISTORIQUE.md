# Historique des séances

Ce fichier résume les séances passées, pour pouvoir reprendre le travail sur un autre ordinateur.
À lire avec [Claude.md](Claude.md) (les règles : Claude est le prof, il ne code pas à ma place) et [PROGRESSION.md](PROGRESSION.md) (les notions apprises et les points à revoir).

Dernière mise à jour : 21 décembre 2026 (séance 5 terminée : le web en bref et mon premier FastAPI).

Dépôt GitHub : https://github.com/Timo91080/mon-club-foot

---

## 1. Où on en est exactement

**L'étape 3 (le match) est terminée. Parcours accéléré vers FastAPI : les séances 1 à 5 sont faites. La prochaine est la séance 6 (Pydantic et `POST`), la dernière du parcours.**

| Notion | Contenu | État |
|---|---|---|
| 1 | Les conditions (`if` / `elif` / `else`) | ✅ Terminée, questions de vérification réussies |
| 2 | `import` et le module `random` (`randint`, `random`, `choice`) | ✅ Terminée, question de vérification réussie avec un coup de pouce |
| 3 | Les boucles sur un nombre de tours (`for` + `range`, puis `while`) | ✅ Terminée, questions de vérification réussies |
| 4 | La classe `Match` | ✅ Partie 1 (attribut ou variable locale), partie 2 (DRY, méthode `occasion`), partie 3 (les blessés et le résultat, faite en séance 1 du parcours accéléré) |

**🚀 Nouveau plan (décidé le 14 décembre) : le parcours accéléré vers FastAPI.** J'ai demandé si je pourrais faire du FastAPI, avec pour objectif de **tout comprendre d'ici la fin de la semaine** (pas d'être autonome). On a choisi un parcours de 6 séances qui **remplace l'ordre des étapes 4 à 7** de `Claude.md` :
1. Finir la notion 4 en version courte (les blessés, le résultat du match). ✅ Faite le 15 décembre.
2. Les dictionnaires. ✅ Faite le 16 décembre.
3. Plusieurs fichiers et `import`, puis `pip` et l'environnement virtuel. ✅ Faite du 16 au 18 décembre.
4. Les annotations de type. ✅ Faite le 18 décembre.
5. Le web en bref, puis premier FastAPI (`GET /joueurs`). ✅ Faite le 21 décembre.
6. Pydantic et `POST` (créer un joueur, lancer un match depuis le navigateur). **C'est la prochaine séance.**

Mis de côté pour plus tard : SQLite, le mercato, les tests et le calendrier complet. Le détail et l'état de chaque séance sont dans [PROGRESSION.md](PROGRESSION.md).

Contexte : j'avais déjà codé en Python avec des amis sans vraiment comprendre. Maintenant je comprends facilement, et je veux aller vers les API.

**Le code est découpé en 6 fichiers (4 depuis le 16 décembre, plus `donnees.py` et `api.py` depuis le 21 décembre). On lance le championnat avec `python main.py`, et l'API avec `fastapi dev api.py` (le `.venv` doit être actif).**

- **`joueur.py`** (l'effectif) : `import random`, puis la classe `Joueur` : `__init__`, `note_generale`, `peut_jouer` (`return not self.blesse`), `niveau_joueur` (`"Star"`, `"Titulaire"` ou `"Remplaçant"`), `tirer` (`return random.random() < (self.tir / 100)`) et `en_dict()` (tous les attributs, plus `note_generale` et `niveau_joueur`). Le haut du fichier contient encore les vieux exercices des étapes 0 à 2 en commentaire (environ 75 lignes, qu'on peut supprimer).
- **`equipe.py`** (le staff) : `import random`, puis la classe `Equipe` : `__init__`, `ajouter_joueur`, `force_equipe` (avec une clause de garde pour une équipe vide), `choisir_tireur` (une compréhension de liste qui garde les joueurs aptes, puis `random.choice`) et `en_dict()` (`{"nom", "force_equipe", "joueurs": [joueur.en_dict() for joueur in self.joueurs]}`). En bas, un test protégé par `if __name__ == "__main__":` affiche « Test du staff ».
- **`match.py`** (l'arbitrage) : `import random`, puis la classe `Match` :
  - `__init__(self, equipe_a, equipe_b)` crée `self.equipe_a`, `self.equipe_b`, `self.score_a = 0` et `self.score_b = 0` ;
  - `jouer()` fait `for miniute in range(1,91):` avec deux appels, `self.occasion(miniute, self.equipe_a)` puis `self.occasion(miniute, self.equipe_b)` ;
  - `occasion(self, minute, equipe)` : 5 % de chances d'occasion, puis `equipe.choisir_tireur()` et `tirer()`. En cas de but, elle met à jour le bon score avec `if equipe is self.equipe_a:` et affiche le buteur et son équipe. Sinon, elle affiche le tir raté ;
  - `resultat()` renvoie l'objet `Equipe` gagnant, ou `None` en cas de match nul.
- **`donnees.py`** (le recrutement, depuis la séance 5) : `from joueur import Joueur` et `from equipe import Equipe`. Il crée les joueurs, puis `equipe_a` (`"PSG"` : Doué blessé, Mbappé, Dembélé, Messi, Ronaldo, Neymar, Haaland, Kanté, dans cet ordre, donc aux index 0 à 7) et `equipe_b` (`"Équipe B"` : Kane, Sterling, Lewandowski, Salah). Il n'a aucun `print` : il ne fait que préparer les données.
- **`main.py`** (le président) : `from donnees import equipe_a, equipe_b`, `from match import Match` et `import json`. Ensuite :
  - il fait quelques affichages de test sur les équipes ;
  - il lance le **mini-championnat** : `points = {equipe_a.nom: 0, equipe_b.nom: 0}`, 10 matchs avec un nouveau `Match` à chaque tour (3 points par victoire, 1 par nul), puis le classement affiché avec `.items()` ;
  - il affiche `print(equipe_a.en_dict())`, puis `print(json.dumps(equipe_b.en_dict(), indent=2, ensure_ascii=False))`.
- **`api.py`** (le guichet, depuis la séance 5) : `from fastapi import FastAPI`, `from donnees import equipe_a`, puis `app = FastAPI()` et 3 routes :
  - `GET /` → `acceuil()`, qui renvoie `{}` (le message de bienvenue est à ajouter, avec une clé) ;
  - `GET /psg` → `lire_equipe()`, qui renvoie `equipe_a.en_dict()` ;
  - `GET /joueurs/{numero}` → `lire_numero(numero: int)`, qui renvoie `equipe_a.joueurs[numero].en_dict()`. Un commentaire `#numero correspond` n'est pas terminé.
- L'ancien match en vrac et Palmer (notion 3) ont disparu du code actif. On les retrouve dans l'historique Git.
- **L'environnement virtuel `.venv`** (séance 3B) : Python 3.14.5, avec FastAPI 0.168.2 installé via `pip install "fastapi[standard]"` (59 bibliothèques, 88 Mo). Il est ignoré par Git. VS Code l'utilise (`('.venv')` en bas à droite).
- **`requirements.txt`** : la liste des bibliothèques avec leurs versions exactes, en UTF-8.

- **Les annotations de type** (séance 4) : toutes les méthodes des trois classes sont annotées. `equipe.py` importe `Joueur` et `match.py` importe `Equipe`, uniquement pour les annotations. VS Code est en mode d'analyse `basic` (réglage Type Checking Mode).

**Reste en suspens :**
- La séance 4 est committée (« seance4 »). La séance 5 (`donnees.py`, `api.py`, `main.py`, et les fichiers de suivi) **n'est pas encore committée**. Dans `joueur.py`, un commentaire égaré `#numero correpo` (ligne 111) est à supprimer avant le commit.
- `/joueurs/50` renvoie un 500 (`IndexError`) au lieu d'un 404 propre (« joueur introuvable »). C'est à traiter plus tard (`HTTPException`).
- Bonus possible : de vrais numéros de maillot (un attribut `numero_maillot` dans `Joueur`, une recherche dans la liste, et un 404 si on ne trouve pas).
- Limite connue : si **tous** les joueurs d'une équipe sont blessés, `random.choice` sur une liste vide plantera (`IndexError`). Ce n'est pas traité.
- Nettoyage facultatif :
  - quelques retraits ne sont pas des multiples de 4 espaces : les `return` de `note_generale`, de `niveau_joueur` et de la clause de garde de `force_equipe`, ainsi que les deux appels à `occasion` dans `jouer()`, qui sont à 15 espaces au lieu de 12 ;
  - `miniute` est une faute de frappe pour `minute` ;
  - `def  occasion(self,minute,equipe)` : il y a deux espaces après `def`, et il manque les espaces après les virgules (PEP 8).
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

**Notion 4, la classe `Match` (séance du 14 décembre) :**
- **Partie 1, attribut ou variable locale** (comparaison : la feuille de match, qu'on garde, et la tête de l'arbitre, qui oublie). Étape 0 réussie avant de coder : les équipes et les scores en `self.`, `minute` et `tireur` en variables locales, parce que le score sert encore après le match et pas le tireur.
- Bugs rencontrés et corrigés avec des indices :
  - `_init__` avec un seul `_` au début ;
  - `def jouer` décalé dans `__init__` ;
  - `IndentationError: unexpected indent` (des lignes du même bloc à 19 et 21 espaces). J'ai appris Tab / Shift + Tab et l'indicateur `Col` de VS Code ;
  - `AttributeError: 'Match' object has no attribute 'score_final'` : `score_final` était une variable locale. J'ai compris que c'était « la tête de l'arbitre », puis j'ai confondu les cases de l'objet avec ses méthodes (`match.jouer`). Un tableau des `self.` de `__init__` m'a débloqué : `match.score_a` et `match.score_b`.
- Questions réussies : les deux « Score final » identiques (dedans et dehors) prouvent que le score est gardé. Entre les deux blocs d'occasion, seuls `equipe_a`/`equipe_b` et `score_a`/`score_b` changent.
- **Partie 2, DRY** (comparaison : un seul schéma de corner, avec « côté gauche » ou « côté droit » en paramètre). J'ai écrit `occasion` à ma façon : c'est elle qui choisit le bon score avec `is`, au lieu de laisser `jouer()` le faire. C'est valable. `jouer()` est passée de 10 lignes copiées-collées à 2 appels.
- Le score final avec les noms : j'ai écrit les noms à la main (« Équipe A », puis « PSG ») sans voir le problème, même après le test du renommage. Fatigué, j'ai demandé la solution, qui m'a été donnée et expliquée : `{match.equipe_a.nom}`. L'argument qui compte : au match retour, un texte écrit à la main afficherait les mauvais noms.

### Parcours accéléré vers FastAPI 🚀

**Séance 1, finir le match (15 décembre) ✅ :**
- L'organisation de la semaine a été fixée : une séance par jour, de mardi 15 (séance 1) à dimanche 20 (séance 6). Indice précis dès le premier blocage, pas de remarques de style sauf si ça casse, et un commit avec un vrai message à la fin de chaque séance.
- **Les blessés ne tirent plus** (comparaison : le kiné qui ne garde que les joueurs aptes sur la feuille de match). `choisir_tireur` a été écrit en version boucle, puis en compréhension de liste. C'est la même écriture que la suggestion de VS Code que je n'avais pas comprise à l'étape 2. Bugs en route :
  - un `not` à l'envers ;
  - un `return` dans la boucle (seuls Mbappé et Kane marquaient) ;
  - `liste = joueur` au lieu de `append` ;
  - un `return` oublié (`'NoneType' object has no attribute 'nom'`).
  Un squelette en français m'a débloqué.
- **Le résultat** : `resultat()` affichait d'abord avec des `print` et renvoyait deux types différents. Corrigée : elle renvoie l'objet `Equipe` gagnant ou `None` (mon choix, accepté). L'argument qui m'a convaincu : FastAPI envoie au navigateur ce que la fonction **renvoie**, pas ce qu'elle affiche. Ensuite, le résultat était appelé mais jamais rangé, et donc perdu. Corrigé avec `gagnant = match.resultat()` et `if gagnant:`.
- Question de vérification réussie après une relance : `[j.nom for j in ...]` garde des noms, et `> 90` exclut Mbappé, qui a 90.

**Séance 2, les dictionnaires (16 décembre) ✅ :**
- J'avais commité la séance 1 avec le message « seance 1 ». Durée conseillée : environ 1 h 30 à 2 h par jour, mieux vaut concentré que fatigué.
- Le concept (comparaison : des casiers avec le nom du joueur dessus, au lieu de casiers numérotés) : clés, `KeyError`, `.get()`, `in`, `.items()`. Et pourquoi c'est indispensable : le JSON s'écrit presque comme un dictionnaire, et FastAPI fait la conversion.
- **Partie A, le mini-championnat** sur 10 matchs avec un dictionnaire `points` : réussi du premier coup. Question réussie : un seul `Match` réutilisé additionnerait les scores, parce que `__init__` ne s'exécute qu'une fois.
- **Partie B, `en_dict()`** pour `Joueur` et `Equipe` (une compréhension de liste qui appelle `en_dict()` sur chaque joueur), puis `json.dumps`. J'avais oublié la note et le niveau (consigne), laissé `equipe_b.en_dict()` sans `print` (valeur perdue, le même piège que la veille) et mis `import json` en bas. Tout a été corrigé.
- Question réussie : les guillemets simples deviennent doubles, et `True` devient `true` en JSON.

**Séance 3, partie A, plusieurs fichiers (16 décembre, le même jour que la séance 2) ✅ :**
- Le concept (comparaison : les services du club, et le président qui les appelle) : un fichier = un module, `from equipe import Equipe`, et le piège de Python : **importer un fichier l'exécute en entier**, d'où `if __name__ == "__main__":`.
- Premier découpage, avec beaucoup d'erreurs :
  - un **import circulaire** (`joueur.py` importait `Equipe` et `Match`, qui importaient `Joueur`) ;
  - les joueurs créés dans `joueur.py`, donc `NameError` sur `doue` dans `main.py` ;
  - `from pytest import Class` et `import pytest` ajoutés par une suggestion de VS Code ;
  - `equipe_a` créée deux fois ;
  - une ligne indentée par erreur.
  Tout a été corrigé avec la règle « chaque fichier importe ce qu'il utilise lui-même ».
- J'ai été coincé dans le Python interactif (`>>>`) après un Shift + Entrée. On en sort avec `exit()`.
- Le test de `__name__` : je pensais que « Test du staff » ne s'affichait pas sans le `if`, mais il était en première ligne, au-dessus de 190 lignes (Claude l'a montré sur une copie des fichiers). ✅ Question réussie : c'est la première ligne de `main.py` qui importe `equipe`.

**Séance 3, partie B, `pip` et l'environnement virtuel (17 et 18 décembre) ✅ :**
- Le concept : `pip` est l'agent qui va chercher des bibliothèques sur le marché PyPI, et l'environnement virtuel est l'effectif propre à chaque club.
- Commandes faites moi-même, après explication de chacune :
  - `python -m venv .venv`, puis `.venv\Scripts\Activate.ps1` et `pip --version` (le chemin contient `.venv`) ;
  - `pip install "fastapi[standard]"`, puis `pip list` ;
  - `pip freeze > requirements.txt`, puis la sélection de l'interpréteur dans VS Code.
- Piège rencontré : sous PowerShell 5, `>` a écrit `requirements.txt` en UTF-16 (illisible). Il a été recréé avec `pip freeze | Out-File -Encoding utf8 requirements.txt`.
- ✅ Question réussie : on committe `requirements.txt` et pas `.venv`, parce que `.venv` se recrée à partir de `requirements.txt`. En plus, `.venv` pèse 88 Mo et ne vaut que pour ce PC.

**Séance 4, les annotations de type (18 décembre) ✅ :**
- Le concept (comparaison : l'étiquette sur le casier, que le vestiaire ignore, que l'intendant utilise et que le vigile vérifie) : Python ignore les annotations, VS Code s'en sert, et FastAPI les vérifie. C'était le rappel de l'étape 2, où `note_generale` n'était pas reconnu dans la boucle.
- Les trois classes ont été annotées. Erreurs corrigées : `en_dict -> None`, `self.joueurs = list[Joueur] = []` (`TypeError`), `jouer -> bool` et `equipe_a: str` au lieu de `Equipe`. Le programme tournait même avec ces annotations fausses.
- Point 4 : `note_generale` est maintenant en jaune dans `force_equipe`. Pour forcer les suggestions : Ctrl + Espace après le point.
- Points 5 et 6 : `"vingt"` comme âge ne fait pas planter Python, mais VS Code en mode `basic` le souligne en rouge. C'était la seule erreur de type de tout le projet.
- ✅ Question réussie : FastAPI refusera `/joueurs/abc`, parce que lui vérifie les annotations.

**Séance 5, le web en bref et mon premier FastAPI (21 décembre, un jour après la date prévue) ✅ :**
- La séance 4 avait été committée (« seance4 »).
- **Partie A, le web** (comparaison : le guichet du stade, avec le supporter = client, le guichetier = serveur, et le tampon = code de statut) : requête, réponse, adresse (`127.0.0.1`, le port `8000`, la route), GET et POST, les codes 200, 404, 422 et 500, et le JSON.
- **Préparation** : `donnees.py` créé (les joueurs et les équipes, sans `print`), puis `main.py` passé à `from donnees import equipe_a, equipe_b`. Le championnat marche comme avant. ✅ Question réussie : un `print` dans `donnees.py` s'afficherait à chaque import.
- **Partie B, `api.py`** (exemple vu : une API de stades). Erreurs corrigées avec des indices :
  - une liste `psg` recopiée à la main, avec `psg[nom]` (`No overloads for "__getitem__"`) ;
  - un paramètre `nom` inutile ;
  - `from equipe import en_dict` (« unknown import symbol ») ;
  - `Joueur[numero]` (« Expected no type arguments for class ») ;
  - `.en_dict` sans parenthèses (`Type "() -> dict" is not assignable`) ;
  - `{"bienvenue"}`, qui est un set.
  J'ai aussi cherché une boucle pour prendre un joueur, alors que l'index suffit.
- Serveur lancé avec `fastapi dev api.py`. Claude a aussi interrogé le serveur de son côté (`/`, `/joueurs/0`, `/joueurs/abc`, `/joueurs/50`) : ces requêtes apparaissent dans les journaux du terminal. Résultats : 200, 200, 422 et 500 (`IndexError`).
- ✅ Questions réussies : la fonction n'est pas appelée pour `abc` (422 = la faute du supporter, 500 = la faute du guichetier). `/joueurs/7` donne Kanté, et `/joueurs/8` donne 500.
- Points expliqués à ma demande :
  - **à quoi sert `numero`** (sans lui, une route par joueur ; c'est l'index, pas le maillot) ;
  - **la réponse 422 morceau par morceau** ;
  - **ce qui se passe au démarrage du serveur** : je pensais que les routes étaient lues l'une après l'autre au lancement. En fait, elles sont seulement inscrites, et chaque ligne du terminal est une requête reçue.
- Pause outils : j'ai voulu réactiver l'autocomplétion pour les commentaires.
  - **Gemini Code Assist** : d'abord l'erreur « The caller does not have permission » (le réglage `geminicodeassist.project` des paramètres VS Code pointe vers un projet Google Cloud inaccessible), puis « This client is no longer supported for Gemini Code Assist for individuals ». La version gratuite ne marche plus dans VS Code, Google renvoie vers son éditeur **Antigravity**. Claude s'était trompé en disant qu'elle était gratuite dans VS Code.
  - **GitHub Copilot Free** est connecté, mais le quota de suggestions est épuisé (100 %) jusqu'au **1ᵉʳ janvier**.
  - Décision : je reste sur VS Code sans autocomplétion pour la fin du parcours.

### Git (en avance sur l'étape 4)
- J'ai fait mes premiers commits et push depuis VS Code. Les derniers s'appellent « ajout » (10 décembre) et « ajout encore ». Conseil reçu : écrire un message qui dit ce qui a été fait (par exemple « Notion 3 : match sur 90 minutes et tirs de Palmer »).
- Problème rencontré : le commit semblait « lent ». En fait, Git attendait le message dans l'onglet `COMMIT_EDITMSG`. Il faut écrire le message sur la ligne 1, **sans `#`**, enregistrer puis fermer l'onglet.
- Les notions Git (commit, push, pull, historique) restent à expliquer proprement à l'étape 4.

---

## 3. Comment on travaille (ce qui marche bien avec moi)

- **Les tableaux « tour par tour »** pour dérouler une boucle m'aident beaucoup à comprendre.
- **Les comparaisons avec le foot** (le kiné qui passe voir chaque joueur, l'arbitre qui siffle la fin, la fiche joueur vierge pour une classe, la feuille de match, le chrono de l'arbitre, le panneau d'affichage et le speaker…).
- **Tester moi-même** une hypothèse (modifier, lancer, observer, remettre) marche mieux que de lire une explication. Ça marche aussi pour **provoquer un bug rare** (forcer une valeur à 0).
- **Avancer par petites étapes** (A, B, C) en lançant le fichier après chacune.
- **Des indices de plus en plus précis.** Quand je bloque plusieurs fois sur l'indentation, un « squelette » en français avec le nombre d'espaces par ligne m'aide.
- **Quand je suis fatigué**, je demande la solution directement : on me la donne, expliquée morceau par morceau, puis on propose de s'arrêter là.
- **Réponses courtes quand je pose une question simple.** Quand je demande juste « est-ce que le début est bon ? », il faut répondre oui ou non avec l'essentiel, et ne pas lister tout ce qui manque (je sais que le code n'est pas fini).
- Je ne vois pas toujours la sortie du terminal dans le chat : Claude lit `joueur.py` et le lance lui-même avec `python joueur.py` pour voir le résultat. **Il faut relire le fichier à chaque fois**, parce que je modifie parfois des lignes sans le dire.

## 4. Mes tendances à surveiller

- **L'indentation** : c'est mon erreur la plus fréquente (mauvais nombre d'espaces, `return` au mauvais niveau, code d'utilisation placé dans la classe, `if` imbriqué au mauvais niveau, 2 ou 7 espaces au lieu de 4 ou 8).
- **Le bon endroit pour une ligne** : dans la boucle, dans un `if` ou après la boucle ? Je dois me demander combien de fois la ligne doit s'exécuter (à chaque tour, seulement dans un cas, ou une seule fois à la fin).
- **Une variable créée dans un `if`** : penser à lui donner une valeur de départ avant la boucle.
- **Les variables en double** (`nb_de_buts = comptage_buts`, `nb_tentative = tentative_tir`) : j'ai tendance à recopier une valeur dans une nouvelle variable alors qu'on peut utiliser l'originale.
- **Classe, objet et liste** : je confonds parfois à qui appartient une méthode (`equipe_a.niveau_joueur()`, `equipe_a.joueurs.nom`), ou la case d'un objet avec une de ses méthodes (`match.jouer` pris pour une case de la feuille de match).
- **Le texte écrit à la main** : je ne vois pas encore seul qu'un nom écrit en dur (`"PSG"`) ne suivra pas l'objet. Il faut se demander : « est-ce que ça marche encore pour un autre match ? »
- **Variable ou appel de fonction** : bien vérifier que je sais si une ligne refait une action ou relit un résultat déjà rangé.
- **Appeler sans récupérer** : j'appelle une méthode qui renvoie une valeur sans la ranger ni l'afficher (`match.resultat()`, puis `equipe_b.en_dict()`). Il faut se demander : « qui reçoit ce qu'elle renvoie ? »
- **Je réponds souvent « quoi » sans « pourquoi »** aux questions de vérification. Il faut me redemander l'explication (c'est encore arrivé à la notion 3).
- **Je saute parfois des points de la consigne** ou j'oublie de tester ce que je viens d'écrire.
- **Les suggestions automatiques** de VS Code et le bouton ✨ : penser à écrire mon code et mes messages de commit moi-même. Le chat de Copilot est en mode « Agent », qui peut modifier mes fichiers : ne pas lui faire écrire le code du parcours.
- **Recopier des données au lieu de passer par l'objet** (la liste `psg` recopiée à la main en séance 5) : le chemin part toujours de l'objet (`equipe_a.joueurs[numero].en_dict()`).

---

## 5. Pour reprendre sur un autre PC

1. Sur l'ancien PC : vérifier que tout est committé et envoyé sur GitHub (`git status` doit dire « nothing to commit », puis `git push`).
2. Sur le nouveau PC : installer Python (au moins 3.12), VS Code et Git.
3. Récupérer le projet : `git clone https://github.com/Timo91080/mon-club-foot.git`. Si le projet est déjà sur le PC, un `git pull` dans le dossier suffit.
4. Ouvrir le dossier `mon-club-foot` dans VS Code, puis **recréer l'environnement virtuel** (il n'est pas sur GitHub). Dans le terminal de VS Code, à la racine du projet :
   - `python -m venv .venv`
   - `.venv\Scripts\Activate.ps1` : si PowerShell refuse, faire d'abord `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`
   - `pip install -r requirements.txt`
   - dans VS Code, Ctrl + Shift + P → `Python: Select Interpreter` → choisir `.venv`
   - pour vérifier : `python main.py` (le championnat), puis `fastapi dev api.py` et `http://127.0.0.1:8000/docs` dans le navigateur (l'API)
5. Lancer Claude Code et lui dire :
   > « Lis Claude.md, PROGRESSION.md et HISTORIQUE.md, puis fais-moi un rappel de là où on en était. »

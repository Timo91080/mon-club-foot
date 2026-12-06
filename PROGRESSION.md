# Ma progression

## Étape en cours

**Étape 3 : le match** (conditions, boucles, module `random`).

- Notion en cours : les conditions (`if` / `elif` / `else`).
  - ✅ Points 1 et 2 de l'exercice : `force_equipe` avec une clause de garde, et la méthode `niveau_joueur`.
  - 🔄 Point 4 : boucle d'affichage du nom et du niveau de chaque joueur (à finir, et retirer le `()` de la ligne 156).
  - ❌ Point 3 : la méthode `peut_jouer`.
  - L'état détaillé est dans [HISTORIQUE.md](HISTORIQUE.md).

### Étapes terminées

- ✅ Étape 2, les équipes : listes, boucle `for`, accumulateur, `enumerate`, classe `Equipe` qui contient des `Joueur` (méthodes `ajouter_joueur` et `force_equipe`, dans `joueur.py`). Le bonus `afficher_compo` n'a pas été fait.
- ✅ Étape 1, les joueurs : variables et types, fonctions, classe `Joueur` avec `__init__`, `self` et la méthode `note_generale` (fichier `joueur.py`).
- ✅ Étape 0, mise en route : Python est installé en deux versions (`python` lance la 3.12.6, `py` lance la 3.13.2). On utilise toujours `python`. Premier script `bonjour.py` lancé.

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
- **Déboguer avec `print`** : un `print` temporaire dans une boucle permet de voir chaque tour.
- **`AttributeError`** : on demande à un objet quelque chose qu'il n'a pas (`'list' object has no attribute 'nom'`). Une méthode n'existe que dans la classe où elle est écrite.
- **`ZeroDivisionError`** : diviser par 0 fait planter le programme, par exemple avec une équipe sans joueur. On s'en protégera avec les conditions.
- **Indentation = syntaxe** : Python impose l'indentation. Les autres règles de la PEP 8 ne sont que des conventions, à respecter soi-même.
- **Lire un traceback** : on le lit de bas en haut. La dernière ligne donne le type d'erreur (`NameError` = nom inconnu), les lignes au-dessus donnent le numéro de la ligne fautive.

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
- **Créer un objet puis appeler ses méthodes** : j'avais oublié de créer l'objet `Equipe`, et j'ai d'abord écrit le code d'utilisation **dans** la classe au lieu d'en dessous.

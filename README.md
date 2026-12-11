# DoneRight

DoneRight est notre mini-projet DevOps : un gestionnaire de tâches en ligne de
commande écrit en Python. Le code se trouve dans le paquet `DoneRight` et les
tâches sont conservées dans `tasks.json`, dans le dossier courant.

**Nour el houda fria · manel awled ali · ghassen ghrairi · Mehri jasser**

## Démarrer sous Windows

Avec Python 3.10 ou plus récent, ouvrir PowerShell et lancer :

```powershell
git clone https://github.com/bxr-jasser/DoneRight-.git
cd DoneRight-
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python -m pytest -q
```

## Essayer les commandes disponibles

```powershell
python -m DoneRight.cli add "Réviser Git" --priority haute
python -m DoneRight.cli add "Relire le TD"
python -m DoneRight.cli list
python -m DoneRight.cli stats
python -m DoneRight.cli delete 2
python -m DoneRight.cli stats
python -m DoneRight.cli export
```

Les priorités possibles sont `basse`, `normale` et `haute` ; la priorité par
défaut est `normale`. Les commandes doivent être lancées depuis le même dossier
pour retrouver la liste enregistrée.

Les fonctions `delete` et `stats` sont intégrées. Les commandes `done` et
`search` restent à développer par les coéquipiers dans leurs propres branches.
Après leur intégration, le scénario complet prévu est :

```powershell
python -m DoneRight.cli done 1
python -m DoneRight.cli list --pending
python -m DoneRight.cli search "GIT"
```

## Exporter les tâches en CSV

La commande `export` écrit toutes les tâches dans un fichier CSV (encodage
UTF-8). Par défaut, le fichier s'appelle `tasks.csv` et il est créé dans le
dossier courant ; l'option `--output` permet de choisir un autre nom.

```powershell
python -m DoneRight.cli export
python -m DoneRight.cli export --output sauvegarde.csv
```

Colonnes : `id`, `title`, `priority`, `done` (`True` ou `False`) et `created`.
Exemple de contenu :

```csv
id,title,priority,done,created
1,Réviser Git,haute,True,2026-12-11
2,Relire le TD,normale,False,2026-12-11
```

Un export sans tâche produit un fichier contenant seulement la ligne d'en-tête.

## Intégration Git

Chaque fonctionnalité suit le workflow de branches et de commits du projet.

| Fonctionnalité | Branche | État |
| --- | --- | --- |
| Terminer une tâche | `feature/done` | À réaliser par un coéquipier |
| Supprimer une tâche | `feature/delete` | Implémentée et intégrée à `main` |
| Chercher dans les titres | `feature/search` | À réaliser par un coéquipier |
| Compter les tâches par état | `feature/stats` | Implémentée et intégrée à `main` |

Les fonctionnalités restantes devront être testées et proposées par pull
request. Les liens vers les issues et pull requests seront ajoutés lorsqu'ils
auront été créés dans ce dépôt.

## Tests

```powershell
python -m pytest -q
```

Vérification actuelle : **12 tests réussis**.

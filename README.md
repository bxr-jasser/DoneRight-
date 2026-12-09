# DoneRight

DoneRight est le dépôt de notre mini-projet DevOps : un gestionnaire de tâches
en ligne de commande écrit en Python. L'application utilise le module
`taskflow` et conserve les tâches dans `tasks.json`, dans le dossier courant.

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
python -m taskflow.cli add "Réviser Git" --priority haute
python -m taskflow.cli add "Relire le TD"
python -m taskflow.cli list
python -m taskflow.cli stats
python -m taskflow.cli delete 2
python -m taskflow.cli stats
```

Les priorités possibles sont `basse`, `normale` et `haute` ; la priorité par
défaut est `normale`. Les commandes doivent être lancées depuis le même dossier
pour retrouver la liste enregistrée.

Les fonctions `delete` et `stats` sont intégrées. Les commandes `done` et
`search` restent à développer par les coéquipiers dans leurs propres branches.
Après leur intégration, le scénario complet prévu est :

```powershell
python -m taskflow.cli done 1
python -m taskflow.cli list --pending
python -m taskflow.cli search "GIT"
```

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

Vérification actuelle : **9 tests réussis**.

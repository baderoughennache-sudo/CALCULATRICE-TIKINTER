# Calculatrice de Poche (Tkinter)

Une calculatrice simple avec interface graphique, développée avec Tkinter, la bibliothèque graphique standard de Python.

## Aperçu

L'application affiche un écran de saisie ainsi qu'un ensemble de boutons organisés en pavé numérique de type téléphone, avec les opérateurs regroupés sur une ligne dédiée. Le résultat s'affiche au clic sur le bouton `=`, et le bouton `C` permet d'effacer l'écran.

## Prérequis

- Python 3.7 ou version supérieure
- Tkinter (généralement inclus avec l'installation standard de Python)

## Installation

Aucune installation supplémentaire n'est nécessaire si Tkinter est déjà présent. Sur certaines distributions Linux, il peut être nécessaire de l'installer séparément :

```bash
sudo apt-get install python3-tk
```

## Utilisation

Exécuter le script suivant :

```bash
python calculatrice_tkinter.py
```

Une fenêtre s'ouvre avec l'interface de la calculatrice.

## Fonctionnalités

- Addition, soustraction, multiplication et division
- Saisie de nombres décimaux
- Gestion des erreurs (division par zéro, saisie invalide)
- Réinitialisation de l'écran via le bouton `C`

## Structure du code

Le projet est organisé autour d'une classe unique, `MiniCalculator` :

- `_build_key` : construit et stylise un bouton
- `push_char` : ajoute un caractère à l'écran
- `reset_screen` : efface le contenu de l'écran
- `evaluate_expression` : évalue l'expression saisie
- `_show` : affiche un résultat ou un message d'erreur à l'écran

## Limitations connues

Le calcul repose sur la fonction `eval()`, ce qui convient pour un usage local et pédagogique, mais n'est pas recommandé pour une application destinée à traiter des entrées non fiables.

## Licence

Projet libre d'utilisation à des fins d'apprentissage.

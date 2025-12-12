# Projet COMPIL - semestre 7

## Table des matières
1. [Membres du groupe](#membres-du-groupe)
2. [Description du projet](#description-du-projet)
3. [Prérequis](#prérequis)
4. [Installation](#installation)
5. [Utilisation](#utilisation)


---

## Membres du groupe

- **Nathan Blanpain** - [nathan.blanpain@telecomnancy.eu](mailto:nathan.blanpain@telecomnancy.eu)
- **Alexis Godard** - [alexis.godard@telecomnancy.eu](mailto:alexis.godard@telecomnancy.eu)
- **Paul Musial** - [paul.musial@telecomnancy.eu](mailto:paul.musial@telecomnancy.eu)
- **Nathael Panel-Roques** - [nathael.panel-roques@telecomnancy.eu](mailto:nathael.panel-roques@telecomnancy.eum)

## Description du projet

- **Sujet :** Réaliser la première partie d'un compilateur Jura jusqu'à l'AST
- **Approche choisie :** Analyse descendante avec Python grâce à l'outil ANTLR 4

## Prérequis

- **Langage(s) :** Python 3.10
- **Dépendances :** Voir le fichier `requirements.txt` pour les modules Python nécessaires.

## Installation
### Étapes générales :

1. Clonez ce dépôt :
   ```bash
   git clone https://gibson.telecomnancy.univ-lorraine.fr/projets/2526/PCL/projet/FISE-groupe-15.git
   cd FISE-groupe-15
   ```

2. Créez un environnement python virtuel
    ```bash
    python3 -m venv venv
    ```

3. Activez l'environnement
    ```bash
    source venv/bin/activate
    ```
    Sous windows :
    ```bash
    .\venv\Scripts\activate
    ```

4. Pour installer les modules requis, exécutez le script build.sh
    ```bash
   ./build.sh
   ```
   
Le script doit afficher: 
    ```
    Opération terminée
    ```


## Exécution

1. Allez dans le dossier `App`
    ```bash
    cd App
    ```

2. Vous pouvez mettre vos fichiers texte avec du Jura à analyser dans le dossier ```User```

3. Pour lancer l'analyse :
    ```bash
    python3 main_jura.py
    ```
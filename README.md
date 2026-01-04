# Benchmarking et Analyse Comparative de Méthodes de Recherche

## Auteurs

**Binôme 2IA :**
- Adjada Obine 
- Yapo Laura 
## Description du Projet

Ce projet constitue une analyse comparative approfondie de plusieurs algorithmes de recherche classiques appliqués à des problèmes de résolution de puzzles. L'objectif est d'évaluer et de comparer les performances de différentes stratégies de recherche (BFS, DFS, Iterative Deepening, A*, IDA*) selon plusieurs critères : temps d'exécution, consommation mémoire, nombre de nœuds explorés et qualité des solutions.

**Contexte académique :** Master Informatique - Semestre 1 - Introduction à l'Intelligence Artificielle  
**Université d'Artois - Faculté des Sciences Jean Perrin**

---

## Objectifs

- **Implémenter** plusieurs algorithmes de recherche (informés et non-informés)
- **Comparer** leurs performances sur différents types de problèmes
- **Analyser** les forces et limites de chaque méthode
- **Synthétiser** les tendances générales et expliquer les résultats observés

Les métriques d'évaluation incluent :
- Temps de calcul (en secondes)
- Espace mémoire utilisé (en Ko/Mo)
- Nombre de nœuds visités et stockés
- Longueur de la solution trouvée

---

##  Problèmes Étudiés

## Problèmes testés

### 1. Rush Hour
- **Description** : Puzzle de parking 6×6
- **Objectif** : Faire sortir la voiture rouge
- **Heuristiques** : 
  - `blocking` : distance + nombre de véhicules bloquants
  - `distance` : distance simple à la sortie
- **Niveaux** : easy (2-5 mouvements), medium (8-15), hard (15-25), expert (25-40)

### 2. Taquin (8-Puzzle)
- **Description** : Grille 3×3 avec tuiles numérotées 1-8 et une case vide
- **Objectif** : Ordonner les tuiles (1,2,3,4,5,6,7,8,vide)
- **Heuristiques** :
  - `manhattan` : somme des distances de Manhattan de chaque tuile
  - `misplaced` : nombre de tuiles mal placées
- **Niveaux** : easy (5-10 mouvements), medium (15-25), hard (30-50), expert (60-100)

### 3. Labyrinthe
- **Description** : Grille 20×20 avec obstacles
- **Objectif** : Aller de (0,0) à (19,19) en évitant les obstacles
- **Heuristiques** :
  - `manhattan` : distance de Manhattan au but
  - `euclidean` : distance euclidienne au but
- **Niveaux** : easy (10% obstacles), medium (20%), hard (30%), expert (35%)

## Algorithmes testés

Les 6 algorithmes suivants sont testés sur **chaque** problème :

1. **BFS** - Recherche en largeur
2. **DFS** (profondeur limitée à 50)
3. **Iterative Deepening**
4. **A*** avec heuristique 1
5. **A*** avec heuristique 2
6. **IDA*** avec heuristique 1

**Total des tests** : 3 problèmes × 4 niveaux × 3 instances × 6 algorithmes = **216 tests**

---



## Installation et Utilisation

### Prérequis
- Python 3.8 ou supérieur
- pip (gestionnaire de paquets Python)

### Installation

```bash
# Cloner le dépôt
git clone https://github.com/obine_adjada/benchmarking_2ia.git
cd benchmarking_2ia

# Créer un environnement virtuel (recommandé)
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate

# Installer les dépendances
pip install -r requirements.txt
```

### Dépendances Principales

```
numpy>=1.21.0
pandas>=1.3.0
matplotlib>=3.4.0
seaborn>=0.11.0
psutil>=5.8.0
tqdm>=4.62.0
```

### Exécution des Benchmarks

Fonction principale
python main.py
```

---

## Résultats Préliminaires

### Observations Générales

**Algorithmes Non-Informés :**
- **BFS** : Garantit l'optimalité mais consomme beaucoup de mémoire sur les grandes instances
- **DFS** : Rapide et économe en mémoire mais ne garantit pas l'optimalité
- **ID** : Bon compromis, mais peut revisiter des nœuds

**Algorithmes Informés :**
- **A\*** : Excellentes performances avec une bonne heuristique, optimal mais gourmand en mémoire
- **IDA\*** : Très économe en mémoire, optimal, mais peut avoir des temps d'exécution plus longs

### Facteurs d'Influence

1. **Taille du problème** : Impact exponentiel sur le temps et la mémoire
2. **Qualité de l'heuristique** : Déterminante pour A* et IDA*
3. **Structure du problème** : Certains problèmes favorisent certaines stratégies

---

##  Méthodologie d'Expérimentation

### Plan d'Expériences

Pour chaque combinaison (algorithme × problème × taille) :
- ✅ 10 instances différentes avec initialisations aléatoires
- ✅ 3 répétitions par instance pour la fiabilité statistique
- ✅ Timeout de 5 minutes par exécution
- ✅ Limite mémoire de 4 Go

### Analyses Statistiques

- Moyennes et écarts-types des métriques
- Tests de significativité (t-test, ANOVA)
- Visualisations comparatives (box plots, courbes)
- Analyse de la scalabilité (temps vs taille)

---
cd 

### Documentation Technique
- [Documentation Python](https://docs.python.org/3/)
- [NumPy Documentation](https://numpy.org/doc/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Matplotlib Gallery](https://matplotlib.org/stable/gallery/index.html)


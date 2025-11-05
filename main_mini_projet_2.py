# on cherche le chemin au cout cumule minimal dans une grille (Dijkstra simplifie)


# 1️ er etape importation des modules 
import numpy as np
import heapq  # pour la file de priorite

# 2️ eme etape 
# modelisation de la grille
# creation d'une grille 2D avec les couts pour chaque cellule
grille_couts = np.array([
    [1, 3, 1, 2, 9],
    [2, 1, 8, 1, 2],
    [3, 2, 1, 5, 3],
    [5, 2, 3, 1, 4],
    [2, 3, 4, 2, 1]
])

# les coordonnees du depart et de l'arrivee
DEPART = (0, 0)
ARRIVEE = (4, 4)  # changer selon la taille de la grille si nécessaire

# 3️ eme etape : initialisation des structures de l'algorithme
# matrice des distances initialisée à l'infini sauf pour la case départ
distances = np.full(grille_couts.shape, np.inf)
distances[DEPART] = 0

# ensemble des noeuds deja visites
visites = set()

# file de priorite : tuples (cout_total, coordonnees)
file_priorite = [(0, DEPART)]

# dictionnaire des prédécesseurs pour reconstruire le chemin
predecesseurs = dict()

# 4️ eme etape : boucle principale de Dijkstra
while file_priorite:
    # 4.1 extraction du noeud avec le cout minimal
    current_cost, actuel = heapq.heappop(file_priorite)
    
    # 4.2 Ignorer si déjà visité
    if actuel in visites:
        continue
    
    # 4.3 Marquer comme visité
    visites.add(actuel)
    
    # 4.4 Arrêter si on a atteint l'arrivée
    if actuel == ARRIVEE:
        break
    
    x, y = actuel
    
    # 4.5 parcours des voisins : droite, gauche, bas, haut
    for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
        nx, ny = x + dx, y + dy
        
        # verifier que le voisin est dans la grille
        if 0 <= nx < grille_couts.shape[0] and 0 <= ny < grille_couts.shape[1]:
            voisin = (nx, ny)
            nouveau_cout = distances[actuel] + grille_couts[nx, ny]
            
            # 4.6 mise à jour si le nouveau coût est inferieur
            if nouveau_cout < distances[voisin]:
                distances[voisin] = nouveau_cout
                heapq.heappush(file_priorite, (nouveau_cout, voisin))
                predecesseurs[voisin] = actuel

# 5️ eme etape: reconstruction du chemin
chemin = []
current = ARRIVEE

while current != DEPART:
    chemin.append(current)
    current = predecesseurs[current]

chemin.append(DEPART)  # ajouter le départ
chemin.reverse()       # remettre dans l'ordre départ → arrivée

# 6️ eme affichage des resultats
print(f"cout total du chemin : {distances[ARRIVEE]}")
print(f"chemin optimal : {chemin}")

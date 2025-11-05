# on cherche a assigner des clients a des vehicules comme le system de indrive uber ...


# 1 er etape la modelisation des donnees (list , dict , numpy )

# 1.1 importation des modules 
import numpy as np
from math import sqrt

# 1.2 creation des structs des donnees

# pour les vehicules on utilise un list des dicts avec id de vehicule la position et la disponibilite 
# ici j'ai choisi 4 vehicule pour les test 
vehicules = [
    {'id':1,'position':np.array([19,22]),'disponible':True},
    {'id':2,'position':np.array([13,23]),'disponible':False},
    {'id':3,'position':np.array([1,9]),'disponible':True},
    {'id':4,'position':np.array([2,18]),'disponible':True}
    ]

# j'ai met la meme structure de donnee pour les clients en attente un list des dicts contient id_client et la position
clients_en_attente = [
    {'id_client':1 , 'position':np.array([1,4])},
    {'id_client':2 , 'position':np.array([18,2])},
    {'id_client':3 , 'position':np.array([7,49])},
    {'id_client':4 , 'position':np.array([26,12])},
]

# 2 eme etape fonction utilitaire
# on va creer la fonction qui calcule la distance entre deux position 

def calculer_distance(pos1 , pos2 ):
    distance = np.linalg.norm(pos1 - pos2)
    return distance 


# test la fonction 
# print(calculer_distance(vehicules[1]['position'],clients_en_attente[0]['position'])==sqrt((13-1)**2 + (23-4)**2))  return True donc la fonction est travail justement

# 3 eme etape boucle de dispatch (on wrappe dans une fonction pour organiser le code)
def dispatch_clients(vehicules, clients_en_attente):
    # on cree une liste vide pour stocker les assignations
    assignations = []

    # on itere sur chaque client en attente
    for client in clients_en_attente:
        # 3.1 filtrage : on recupere seulement les vehicules encore disponibles
        vehicules_dispos = [v for v in vehicules if v['disponible']]
        
        # si plus aucun vehicule disponible, on sort de la boucle
        if not vehicules_dispos:
            print(f"Plus de véhicules disponibles pour le client {client['id_client']}")
            break
        
        # 3.2 calcul des distances : on calcule la distance entre le client et chaque véhicule dispo
        # ici on utilise map pour appliquer la fonction calculer_distance à tous les véhicules
        distance_list = list(map(lambda v: calculer_distance(client['position'], v['position']), vehicules_dispos))
        
        # 3.3 zip les distances avec les vehicules correspondants
        dist_vehicule = list(zip(distance_list, vehicules_dispos))
        
        # 3.4 cherche le véhicule avec la distance minimale
        distance_min, vehicule_elu = min(dist_vehicule, key=lambda x: x[0])
        
        # 3.5 création du dict d'assignation 
        assignation = {
            'id_client': client['id_client'],
            'id_vehicule': vehicule_elu['id'],
            'distance': distance_min
        }
        assignations.append(assignation)
        
        # 3.6 mise à jour du statut du véhicule
        vehicule_elu['disponible'] = False

    return assignations

# 4 eme etape affiche les assignations 
assignations = dispatch_clients(vehicules, clients_en_attente)


for a in assignations:
    print(f"Client {a['id_client']} -> Véhicule {a['id_vehicule']} (Distance: {a['distance']:.2f})")


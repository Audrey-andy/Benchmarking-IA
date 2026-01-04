"""
Rush Hour - le jeu de parking
Faut sortir la voiture rouge en déplaçant les autres véhicules
"""
import copy

class RushHour:
    """Le problème du parking"""
    
    def __init__(self, grid_size=6):
        self.size = grid_size
        self.exit_row = 2  # sortie toujours sur ligne 2
        self.vehicles = {}
        self.initial_state = {}
    
    def set_instance(self, vehicles_config):
        """
        Configure une instance
        vehicles_config = liste de (id, orientation, position, longueur)
        Exemple: [('R', 'H', (2,0), 2), ('A', 'V', (0,3), 2)]
        
        R = voiture rouge (celle qu'on doit sortir)
        H = horizontal, V = vertical
        (row, col) = position coin haut-gauche
        longueur = 2 ou 3 cases
        """
        self.vehicles = {}
        for vid, ori, pos, length in vehicles_config:
            self.vehicles[vid] = {
                'ori': ori,
                'len': length,
                'initial_pos': pos
            }
        
        # etat initial = positions de tous les vehicules
        self.initial_state = {vid: vdata['initial_pos'] 
                             for vid, vdata in self.vehicles.items()}
    
    def get_initial_state(self):
        return copy.deepcopy(self.initial_state)
    
    def is_goal(self, state):
        """
        Verifie si la voiture rouge est sortie
        Il faut que le rouge touche le bord droit
        """
        if 'R' not in state:
            return False
        
        red_pos = state['R']
        red_length = self.vehicles['R']['len']
        
        # derniere case occupee par le rouge
        red_last_col = red_pos[1] + red_length - 1
        
        # Le rouge doit etre sur la bonne ligne ET toucher le bord
        # J'ai galere ici mais ca marche maintenant
        return (red_pos[0] == self.exit_row and 
                red_last_col == self.size - 1)
    
    def get_successors(self, state):
        """
        Trouve tous les mouvements possibles depuis cet etat
        Retourne liste de (nouvel_etat, action, cout)
        """
        successors = []
        
        # Pour chaque vehicule
        for vid in state.keys():
            orientation = self.vehicles[vid]['ori']
            current_pos = state[vid]
            length = self.vehicles[vid]['len']
            
            if orientation == 'H':
                # Horizontal - peut aller gauche/droite
                row = current_pos[0]
                current_col = current_pos[1]
                
                # Essayer toutes les colonnes possibles
                for new_col in range(self.size - length + 1):
                    if new_col == current_col:
                        continue  # pas de mouvement
                    
                    new_pos = (row, new_col)
                    if self._can_move_to(state, vid, new_pos):
                        new_state = copy.deepcopy(state)
                        new_state[vid] = new_pos
                        
                        direction = "right" if new_col > current_col else "left"
                        distance = abs(new_col - current_col)
                        action = f"{vid}_{direction}_{distance}"
                        
                        successors.append((new_state, action, distance))
            
            else:  # Vertical
                # Vertical - peut aller haut/bas
                col = current_pos[1]
                current_row = current_pos[0]
                
                # Essayer toutes les lignes
                for new_row in range(self.size - length + 1):
                    if new_row == current_row:
                        continue
                    
                    new_pos = (new_row, col)
                    if self._can_move_to(state, vid, new_pos):
                        new_state = copy.deepcopy(state)
                        new_state[vid] = new_pos
                        
                        direction = "down" if new_row > current_row else "up"
                        distance = abs(new_row - current_row)
                        action = f"{vid}_{direction}_{distance}"
                        
                        successors.append((new_state, action, distance))
        
        return successors
    
    def _can_move_to(self, state, vehicle_id, new_pos):
        """
        Verifie si un vehicule peut bouger vers une position
        sans entrer en collision avec les autres
        """
        # Creer grille vide
        grid = [[None for _ in range(self.size)] for _ in range(self.size)]
        
        # Placer tous les vehicules sauf celui qu'on veut bouger
        for vid, pos in state.items():
            if vid == vehicle_id:
                continue
            
            ori = self.vehicles[vid]['ori']
            length = self.vehicles[vid]['len']
            
            # marquer les cases occupees
            if ori == 'H':
                for c in range(length):
                    if 0 <= pos[1] + c < self.size:
                        grid[pos[0]][pos[1] + c] = vid
            else:
                for r in range(length):
                    if 0 <= pos[0] + r < self.size:
                        grid[pos[0] + r][pos[1]] = vid
        
        # verifier si la nouvelle position est libre
        ori = self.vehicles[vehicle_id]['ori']
        length = self.vehicles[vehicle_id]['len']
        
        if ori == 'H':
            for c in range(length):
                if new_pos[1] + c >= self.size:
                    return False
                if grid[new_pos[0]][new_pos[1] + c] is not None:
                    return False
        else:
            for r in range(length):
                if new_pos[0] + r >= self.size:
                    return False
                if grid[new_pos[0] + r][new_pos[1]] is not None:
                    return False
        
        return True
    
    def heuristic(self, state, heuristic_type='blocking'):
        """Calcule l'heuristique pour guider la recherche"""
        if heuristic_type == 'blocking':
            return self._blocking_heuristic(state)
        elif heuristic_type == 'distance':
            return self._distance_heuristic(state)
        else:
            return 0.0
    
    def _distance_heuristic(self, state):
        """
        Heuristique simple: juste la distance a la sortie
        """
        if 'R' not in state:
            return 0.0
        
        red_pos = state['R']
        red_length = self.vehicles['R']['len']
        
        # distance jusqu'a la sortie
        distance = max(0, self.size - (red_pos[1] + red_length))
        
        return float(distance)
    
    def _blocking_heuristic(self, state):
        """
        Heuristique plus avancee: distance + nombre de vehicules bloquants
        Normalement ca devrait etre plus efficace
        """
        if 'R' not in state:
            return 0.0
        
        red_pos = state['R']
        red_length = self.vehicles['R']['len']
        red_row = red_pos[0]
        red_end_col = red_pos[1] + red_length - 1
        
        # distance de base
        distance = max(0, self.size - (red_pos[1] + red_length))
        
        # compter les vehicules qui bloquent le chemin
        blocking = 0
        
        for vid, pos in state.items():
            if vid == 'R':
                continue
            
            ori = self.vehicles[vid]['ori']
            length = self.vehicles[vid]['len']
            
            # seulement les verticaux peuvent bloquer
            if ori == 'V':
                # est-il sur la ligne du rouge ?
                if pos[0] <= red_row < pos[0] + length:
                    # est-il devant le rouge ?
                    if pos[1] > red_end_col:
                        blocking += 1
        
        return float(distance + blocking)
    
    def display(self, state):
        """Affiche l'etat actuel (pour debug)"""
        grid = [['.' for _ in range(self.size)] for _ in range(self.size)]
        
        for vid, pos in state.items():
            ori = self.vehicles[vid]['ori']
            length = self.vehicles[vid]['len']
            
            if ori == 'H':
                for c in range(length):
                    grid[pos[0]][pos[1] + c] = vid
            else:
                for r in range(length):
                    grid[pos[0] + r][pos[1]] = vid
        
        # marquer la sortie
        grid[self.exit_row][self.size - 1] = '→'
        
        print("┌" + "─" * (self.size * 2 - 1) + "┐")
        for row in grid:
            print("│" + " ".join(row) + "│")
        print("└" + "─" * (self.size * 2 - 1) + "┘")


# Generateur d'instances pour les tests
# J'ai essaye de faire des niveaux progressifs

def generate_easy_instances():
    """Instances faciles - 2 a 5 mouvements"""
    instances = []
    
    # Instance 1: tres facile
    instances.append([
        ('R', 'H', (2, 3), 2),  # rouge presque sorti
    ])
    
    # Instance 2: facile
    instances.append([
        ('R', 'H', (2, 2), 2),
        ('A', 'V', (0, 4), 2),
    ])
    
    # Instance 3: facile avec 3 vehicules
    instances.append([
        ('R', 'H', (2, 1), 2),
        ('A', 'V', (1, 3), 2),
        ('B', 'H', (4, 2), 2),
    ])
    
    return instances

def generate_medium_instances():
    """Instances moyennes - 8 a 15 mouvements environ"""
    instances = []
    
    # Instance 1
    instances.append([
        ('R', 'H', (2, 0), 2),
        ('A', 'H', (0, 1), 2),
        ('B', 'V', (1, 3), 2),
        ('C', 'V', (0, 4), 2),
        ('D', 'H', (4, 0), 3),
    ])
    
    # Instance 2 - un peu plus compliquee
    instances.append([
        ('R', 'H', (2, 0), 2),
        ('A', 'V', (0, 2), 2),
        ('B', 'V', (1, 3), 2),
        ('C', 'V', (0, 4), 3),
        ('D', 'H', (3, 2), 2),
        ('E', 'H', (5, 0), 2),
    ])
    
    # Instance 3
    instances.append([
        ('R', 'H', (2, 1), 2),
        ('A', 'H', (0, 0), 2),
        ('B', 'V', (1, 2), 2),
        ('C', 'V', (0, 3), 2),
        ('D', 'V', (1, 4), 2),
        ('E', 'H', (4, 0), 3),
    ])
    
    return instances

def generate_hard_instances():
    """Instances difficiles - 15 a 25 mouvements"""
    instances = []
    
    # Instance 1
    instances.append([
        ('R', 'H', (2, 0), 2),
        ('A', 'H', (0, 0), 2),
        ('B', 'V', (0, 2), 2),
        ('C', 'H', (0, 3), 2),
        ('D', 'V', (1, 4), 3),
        ('E', 'V', (2, 3), 2),
        ('F', 'H', (4, 0), 3),
        ('G', 'V', (4, 3), 2),
    ])
    
    # Instance 2 - encore plus dur
    instances.append([
        ('R', 'H', (2, 0), 2),
        ('A', 'V', (0, 1), 2),
        ('B', 'V', (0, 2), 3),
        ('C', 'H', (0, 3), 2),
        ('D', 'V', (1, 4), 2),
        ('E', 'H', (3, 2), 2),
        ('F', 'V', (3, 4), 2),
        ('G', 'H', (4, 0), 2),
    ])
    
    # Instance 3
    instances.append([
        ('R', 'H', (2, 0), 2),
        ('A', 'H', (0, 0), 3),
        ('B', 'V', (0, 3), 2),
        ('C', 'H', (0, 4), 2),
        ('D', 'V', (1, 2), 2),
        ('E', 'V', (2, 3), 2),
        ('F', 'H', (3, 0), 2),
        ('G', 'V', (3, 2), 2),
        ('H', 'V', (3, 4), 3),
    ])
    
    return instances

def generate_expert_instances():
    """Instances expertes - 25 a 40 mouvements
    TODO: ajouter plus d'instances expertes si on a le temps
    """
    instances = []
    
    # Instance 1: vraiment difficile
    instances.append([
        ('R', 'H', (2, 0), 2),
        ('A', 'H', (0, 0), 2),
        ('B', 'V', (0, 2), 3),
        ('C', 'H', (0, 3), 2),
        ('D', 'V', (1, 1), 2),
        ('E', 'V', (1, 4), 2),
        ('F', 'H', (3, 2), 3),
        ('G', 'V', (3, 0), 2),
        ('H', 'V', (4, 4), 2),
        ('I', 'H', (5, 1), 2),
    ])
    
    return instances
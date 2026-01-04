"""
Taquin (Sliding Puzzle) - Problème classique de recherche
"""
import numpy as np
import random
import copy

class Taquin:
    """Problème du Taquin (n-puzzle)"""
    
    def __init__(self, grid_size=3):
        """
        grid_size : 3 pour 8-puzzle, 4 pour 15-puzzle
        """
        self.size = grid_size
        self.goal_state = self._create_goal_state()
        self.initial_state = None
    
    def _create_goal_state(self):
        """Crée l'état but : 1,2,3,...,n²-1,0"""
        goal = np.arange(1, self.size * self.size).tolist()
        goal.append(0)  # 0 = case vide
        return np.array(goal).reshape(self.size, self.size)
    
    def set_instance(self, initial_config):
        """
        Configure une instance
        initial_config : array numpy ou liste 2D
        """
        if isinstance(initial_config, list):
            self.initial_state = np.array(initial_config)
        else:
            self.initial_state = initial_config.copy()
    
    def get_initial_state(self):
        """Retourne l'état initial"""
        return self.initial_state.copy()
    
    def is_goal(self, state):
        """Vérifie si l'état est le but"""
        return np.array_equal(state, self.goal_state)
    
    def _find_empty(self, state):
        """Trouve la position de la case vide (0)"""
        pos = np.where(state == 0)
        return pos[0][0], pos[1][0]
    
    def get_successors(self, state):
        """
        Génère les successeurs possibles
        Retourne : [(nouvel_état, action, coût), ...]
        """
        successors = []
        empty_row, empty_col = self._find_empty(state)
        
        # 4 mouvements possibles : haut, bas, gauche, droite
        moves = [
            ((-1, 0), 'up'),
            ((1, 0), 'down'),
            ((0, -1), 'left'),
            ((0, 1), 'right')
        ]
        
        for (dr, dc), direction in moves:
            new_row = empty_row + dr
            new_col = empty_col + dc
            
            # verifier limites
            if 0 <= new_row < self.size and 0 <= new_col < self.size:
                # copier l'etat et echanger
                new_state = state.copy()
                new_state[empty_row, empty_col] = new_state[new_row, new_col]
                new_state[new_row, new_col] = 0
                
                successors.append((new_state, direction, 1))
        
        return successors
    
    def heuristic(self, state, heuristic_type='manhattan'):
        """Calcule l'heuristique"""
        if heuristic_type == 'manhattan':
            return self._manhattan_distance(state)
        elif heuristic_type == 'misplaced':
            return self._misplaced_tiles(state)
        else:
            return 0.0
    
    def _manhattan_distance(self, state):
        """Distance de Manhattan : somme des distances de chaque tuile"""
        distance = 0
        for i in range(self.size):
            for j in range(self.size):
                value = state[i, j]
                if value != 0:  # ignorer la case vide
                    # position actuelle : (i, j)
                    # position but : calculer ou value devrait etre
                    goal_row = (value - 1) // self.size
                    goal_col = (value - 1) % self.size
                    distance += abs(i - goal_row) + abs(j - goal_col)
        return distance
    
    def _misplaced_tiles(self, state):
        """Nombre de tuiles mal placées"""
        misplaced = 0
        for i in range(self.size):
            for j in range(self.size):
                value = state[i, j]
                if value != 0 and value != self.goal_state[i, j]:
                    misplaced += 1
        return misplaced
    
    def display(self, state):
        """Affiche l'état (optionnel)"""
        print("\n┌" + "───┬" * (self.size - 1) + "───┐")
        for i in range(self.size):
            row_str = "│"
            for j in range(self.size):
                val = state[i, j]
                if val == 0:
                    row_str += "   │"
                else:
                    row_str += f" {val:1d} │"
            print(row_str)
            if i < self.size - 1:
                print("├" + "───┼" * (self.size - 1) + "───┤")
        print("└" + "───┴" * (self.size - 1) + "───┘")


# ========== GÉNÉRATEURS D'INSTANCES ==========

def generate_solvable_taquin(size=3, num_moves=10):
    """
    Génère un taquin solvable en faisant des mouvements aléatoires
    depuis l'état but
    """
    puzzle = Taquin(grid_size=size)
    state = puzzle.goal_state.copy()
    
    # faire num_moves mouvements aleatoires
    last_move = None
    for _ in range(num_moves):
        successors = puzzle.get_successors(state)
        
        # eviter de revenir en arriere
        if last_move:
            opposite = {'up': 'down', 'down': 'up', 
                       'left': 'right', 'right': 'left'}
            successors = [(s, a, c) for s, a, c in successors 
                         if a != opposite.get(last_move)]
        
        if successors:
            state, last_move, _ = random.choice(successors)
    
    return state


def generate_easy_taquin():
    """Génère 3 instances faciles (3x3, peu de mouvements)"""
    instances = []
    
    # Instance 1 : 5 mouvements
    instances.append(generate_solvable_taquin(size=3, num_moves=5))
    
    # Instance 2 : 7 mouvements
    instances.append(generate_solvable_taquin(size=3, num_moves=7))
    
    # Instance 3 : 10 mouvements
    instances.append(generate_solvable_taquin(size=3, num_moves=10))
    
    return instances


def generate_medium_taquin():
    """Génère 3 instances moyennes"""
    instances = []
    
    for moves in [15, 20, 25]:
        instances.append(generate_solvable_taquin(size=3, num_moves=moves))
    
    return instances


def generate_hard_taquin():
    """Génère 3 instances difficiles"""
    instances = []
    
    for moves in [30, 40, 50]:
        instances.append(generate_solvable_taquin(size=3, num_moves=moves))
    
    return instances


def generate_expert_taquin():
    """Génère 3 instances très difficiles"""
    instances = []
    
    # Configurations connues pour etre difficiles
    # ou simplement beaucoup de mouvements aleatoires
    for moves in [60, 80, 100]:
        instances.append(generate_solvable_taquin(size=3, num_moves=moves))
    
    return instances


# ========== FONCTION DE TEST ==========

if __name__ == "__main__":
    print("Test du Taquin")
    print("="*50)
    
    puzzle = Taquin(grid_size=3)
    
    # generer une instance facile
    easy_instances = generate_easy_taquin()
    puzzle.set_instance(easy_instances[0])
    
    print("\nÉtat initial :")
    puzzle.display(puzzle.get_initial_state())
    
    print("\nÉtat but :")
    puzzle.display(puzzle.goal_state)
    
    initial = puzzle.get_initial_state()
    print(f"\nHeuristique Manhattan : {puzzle.heuristic(initial, 'manhattan')}")
    print(f"Heuristique Misplaced : {puzzle.heuristic(initial, 'misplaced')}")
    
    print(f"\nNombre de successeurs : {len(puzzle.get_successors(initial))}")
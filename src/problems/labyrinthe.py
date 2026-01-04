"""
Labyrinthe - Recherche de chemin avec obstacles
"""
import random
import copy

class Labyrinthe:
    """Problème du labyrinthe"""
    
    def __init__(self, grid_size=20):
        self.size = grid_size
        self.start = (0, 0)
        self.goal = (grid_size-1, grid_size-1)
        self.obstacles = set()
        self.initial_state = None
    
    def set_instance(self, obstacles):
        """
        Configure une instance
        obstacles : set de positions (row, col)
        """
        self.obstacles = obstacles
        self.initial_state = self.start
    
    def get_initial_state(self):
        """Retourne l'état initial (position de départ)"""
        return self.initial_state
    
    def is_goal(self, state):
        """Vérifie si on est arrivé au but"""
        return state == self.goal
    
    def get_successors(self, state):
        """
        Génère les successeurs (4 directions possibles)
        Retourne : [(nouvel_état, action, coût), ...]
        """
        successors = []
        row, col = state
        
        # 4 directions : haut, bas, gauche, droite
        moves = [
            ((-1, 0), 'up'),
            ((1, 0), 'down'),
            ((0, -1), 'left'),
            ((0, 1), 'right')
        ]
        
        for (dr, dc), direction in moves:
            new_row = row + dr
            new_col = col + dc
            new_state = (new_row, new_col)
            
            # verifier les limites et obstacles
            if (0 <= new_row < self.size and 
                0 <= new_col < self.size and
                new_state not in self.obstacles):
                
                successors.append((new_state, direction, 1))
        
        return successors
    
    def heuristic(self, state, heuristic_type='manhattan'):
        """Calcule l'heuristique"""
        if heuristic_type == 'manhattan':
            return self._manhattan_distance(state)
        elif heuristic_type == 'euclidean':
            return self._euclidean_distance(state)
        else:
            return 0.0
    
    def _manhattan_distance(self, state):
        """Distance de Manhattan au but"""
        row, col = state
        goal_row, goal_col = self.goal
        return abs(row - goal_row) + abs(col - goal_col)
    
    def _euclidean_distance(self, state):
        """Distance euclidienne au but"""
        row, col = state
        goal_row, goal_col = self.goal
        return ((row - goal_row)**2 + (col - goal_col)**2)**0.5
    
    def display(self, state):
        """Affiche le labyrinthe (optionnel)"""
        grid = [['.' for _ in range(self.size)] for _ in range(self.size)]
        
        # obstacles
        for obs_row, obs_col in self.obstacles:
            grid[obs_row][obs_col] = '#'
        
        # position actuelle
        curr_row, curr_col = state
        grid[curr_row][curr_col] = '@'
        
        # but
        goal_row, goal_col = self.goal
        if (goal_row, goal_col) != state:
            grid[goal_row][goal_col] = 'X'
        
        # depart
        start_row, start_col = self.start
        if (start_row, start_col) != state:
            grid[start_row][start_col] = 'S'
        
        for row in grid:
            print(''.join(row))


# ========== GÉNÉRATEURS D'INSTANCES ==========

def generate_easy_labyrinthe():
    """Génère 3 instances faciles (peu d'obstacles)"""
    instances = []
    size = 20
    
    # Instance 1 : mur horizontal simple
    obstacles = set()
    for i in range(5, 15):
        obstacles.add((10, i))
    # laisser une ouverture
    obstacles.remove((10, 10))
    instances.append(obstacles)
    
    # Instance 2 : mur vertical simple
    obstacles = set()
    for i in range(5, 15):
        obstacles.add((i, 10))
    obstacles.remove((10, 10))
    instances.append(obstacles)
    
    # Instance 3 : quelques obstacles aleatoires (10%)
    obstacles = set()
    num_obstacles = int(0.10 * size * size)
    while len(obstacles) < num_obstacles:
        obs = (random.randint(0, size-1), random.randint(0, size-1))
        # pas sur start ou goal
        if obs not in [(0, 0), (size-1, size-1)]:
            obstacles.add(obs)
    instances.append(obstacles)
    
    return instances


def generate_medium_labyrinthe():
    """Génère 3 instances moyennes (20% obstacles)"""
    instances = []
    size = 20
    
    for seed in [42, 123, 456]:
        random.seed(seed)
        obstacles = set()
        num_obstacles = int(0.20 * size * size)
        
        while len(obstacles) < num_obstacles:
            obs = (random.randint(0, size-1), random.randint(0, size-1))
            if obs not in [(0, 0), (size-1, size-1)]:
                obstacles.add(obs)
        
        instances.append(obstacles)
    
    return instances


def generate_hard_labyrinthe():
    """Génère 3 instances difficiles (30% obstacles)"""
    instances = []
    size = 20
    
    for seed in [789, 101112, 131415]:
        random.seed(seed)
        obstacles = set()
        num_obstacles = int(0.30 * size * size)
        
        while len(obstacles) < num_obstacles:
            obs = (random.randint(0, size-1), random.randint(0, size-1))
            if obs not in [(0, 0), (size-1, size-1)]:
                obstacles.add(obs)
        
        instances.append(obstacles)
    
    return instances


def generate_expert_labyrinthe():
    """Génère 3 instances très difficiles (35% obstacles)"""
    instances = []
    size = 20
    
    for seed in [161718, 192021, 222324]:
        random.seed(seed)
        obstacles = set()
        num_obstacles = int(0.35 * size * size)
        
        while len(obstacles) < num_obstacles:
            obs = (random.randint(0, size-1), random.randint(0, size-1))
            if obs not in [(0, 0), (size-1, size-1)]:
                obstacles.add(obs)
        
        instances.append(obstacles)
    
    return instances


# ========== FONCTION DE TEST ==========

if __name__ == "__main__":
    print("Test du Labyrinthe")
    print("="*50)
    
    laby = Labyrinthe(grid_size=20)
    
    # generer instance facile
    easy_instances = generate_easy_labyrinthe()
    laby.set_instance(easy_instances[0])
    
    print("\nLabyrinthe (@ = position, X = but, # = obstacle) :")
    laby.display(laby.get_initial_state())
    
    initial = laby.get_initial_state()
    print(f"\nHeuristique Manhattan : {laby.heuristic(initial, 'manhattan')}")
    print(f"Heuristique Euclidean : {laby.heuristic(initial, 'euclidean'):.2f}")
    
    print(f"\nNombre de successeurs : {len(laby.get_successors(initial))}")
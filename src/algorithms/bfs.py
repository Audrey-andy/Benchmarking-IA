"""
BFS - Breadth First Search
Recherche en largeur, on explore niveau par niveau
"""
from collections import deque

def bfs(problem, metrics):
    """
    BFS classique
    Explore tous les etats a distance d avant d'aller a d+1
    """
    metrics.start()
    
    initial_state = problem.get_initial_state()
    
    # cas simple: deja au but
    if problem.is_goal(initial_state):
        final_metrics = metrics.stop(0, True)
        return [], True
    
    # File FIFO: on ajoute a la fin, on retire du debut
    frontier = deque([(initial_state, [])])
    explored = set()
    
    def state_to_tuple(state):
        """Convertit un etat en tuple pour pouvoir le mettre dans un set"""
        # Pour Rush Hour (les etats sont des dicts)
        if isinstance(state, dict):
            items = sorted(state.items())
            return tuple((k, v) for k, v in items)
        # Pour Taquin (numpy arrays)
        elif hasattr(state, 'flatten'):
            return tuple(state.flatten())
        else:
            return tuple(state)
    
    # Boucle principale
    while frontier:
        metrics.update_stored(len(frontier) + len(explored))
        
        state, path = frontier.popleft()
        state_tuple = state_to_tuple(state)
        
        # deja visite ? on passe
        if state_tuple in explored:
            continue
        
        explored.add(state_tuple)
        metrics.increment_visited()
        
        # c'est le but ?
        if problem.is_goal(state):
            final_metrics = metrics.stop(len(path), True)
            return path, True
        
        # explorer tous les voisins
        for successor, action, cost in problem.get_successors(state):
            successor_tuple = state_to_tuple(successor)
            
            if successor_tuple not in explored:
                new_path = path + [action]
                frontier.append((successor, new_path))
    
    # rien trouve
    final_metrics = metrics.stop(0, False)
    return None, False
"""
A* - Algorithme de recherche informee
Comme Dijkstra mais avec une heuristique pour aller plus vite
"""
import heapq

def a_star(problem, metrics, heuristic_type='manhattan'):
    """
    A* classique: f(n) = g(n) + h(n)
    g = cout depuis le debut
    h = estimation jusqu'au but
    """
    metrics.start()
    
    def state_to_tuple(state):
        """Convertit un etat en tuple pour pouvoir le stocker dans un set"""
        # Pour Rush Hour (dicts)
        if isinstance(state, dict):
            items = sorted(state.items())
            return tuple((k, v) for k, v in items)
        # Pour Taquin (numpy arrays)
        elif hasattr(state, 'flatten'):
            return tuple(state.flatten())
        else:
            return tuple(state)
    
    start = problem.get_initial_state()
    
    # cas facile: deja au but
    if problem.is_goal(start):
        final_metrics = metrics.stop(0, True)
        return [], True
    
    # File de priorite (heap)
    counter = 0  # pour departager les egalites de f
    h_start = problem.heuristic(start, heuristic_type)
    frontier = [(h_start, counter, 0, start, [])]
    counter += 1
    
    # Dict pour stocker les meilleurs couts trouves
    best_costs = {}
    
    while frontier:
        metrics.update_stored(len(frontier) + len(best_costs))
        
        f, _, g, state, path = heapq.heappop(frontier)
        state_key = state_to_tuple(state)
        
        # Est-ce qu'on a deja un meilleur chemin vers cet etat ?
        if state_key in best_costs and best_costs[state_key] <= g:
            continue
        
        best_costs[state_key] = g
        metrics.increment_visited()
        
        # But atteint !
        if problem.is_goal(state):
            final_metrics = metrics.stop(len(path), True)
            return path, True
        
        # Explorer les voisins
        for next_state, action, cost in problem.get_successors(state):
            next_key = state_to_tuple(next_state)
            new_g = g + cost
            
            # Si on trouve un meilleur chemin ou si c'est nouveau
            if next_key not in best_costs or new_g < best_costs[next_key]:
                new_h = problem.heuristic(next_state, heuristic_type)
                new_f = new_g + new_h
                new_path = path + [action]
                
                heapq.heappush(frontier, (new_f, counter, new_g, next_state, new_path))
                counter += 1
    
    # Pas de solution trouvee
    final_metrics = metrics.stop(0, False)
    return None, False
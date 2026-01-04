"""
IDA* - Iterative Deepening A*
Comme A* mais utilise beaucoup moins de memoire
"""

def ida_star(problem, metrics, heuristic_type='manhattan'):
    """
    IDA* avec approfondissement iteratif
    Combine les avantages de A* et ID
    """
    metrics.start()
    
    def state_to_tuple(state):
        """Convertit etat en tuple"""
        if isinstance(state, dict):
            items = sorted(state.items())
            return tuple((k, v) for k, v in items)
        elif hasattr(state, 'flatten'):
            return tuple(state.flatten())
        else:
            return tuple(state)
    
    def search(state, g, threshold, path, visited):
        """Recherche recursive avec un seuil qui augmente"""
        f = g + problem.heuristic(state, heuristic_type)
        
        # depasse le seuil ? on arrete cette branche
        if f > threshold:
            return None, f, False
        
        # but trouve
        if problem.is_goal(state):
            return path, threshold, True
        
        state_key = state_to_tuple(state)
        
        # deja visite dans cette iteration
        if state_key in visited:
            return None, float('inf'), False
        
        visited.add(state_key)
        metrics.increment_visited()
        
        min_threshold = float('inf')
        
        # explorer tous les successeurs
        for successor, action, cost in problem.get_successors(state):
            result, new_threshold, success = search(
                successor,
                g + cost,
                threshold,
                path + [action],
                visited.copy()  # copie pour chaque branche
            )
            
            if success:
                return result, new_threshold, True
            
            # garder le plus petit seuil depasse
            if new_threshold < min_threshold:
                min_threshold = new_threshold
        
        return None, min_threshold, False
    
    start = problem.get_initial_state()
    threshold = problem.heuristic(start, heuristic_type)
    
    max_iterations = 100  # pour eviter les boucles infinies
    
    # iterations avec seuils croissants
    for iteration in range(max_iterations):
        visited = set()
        result, threshold, success = search(start, 0, threshold, [], visited)
        metrics.update_stored(len(visited))
        
        if success:
            final_metrics = metrics.stop(len(result), True)
            return result, True
        
        # plus rien a explorer
        if threshold == float('inf'):
            break
    
    # pas de solution trouvee
    final_metrics = metrics.stop(0, False)
    return None, False
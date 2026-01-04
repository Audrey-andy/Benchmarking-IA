"""
Iterative Deepening - Approfondissement iteratif
Combine BFS (optimal) et DFS (peu de memoire)
Meilleur des deux mondes
"""

def iterative_deepening(problem, metrics, max_depth=100):
    """
    Iterative Deepening
    On refait une recherche en profondeur a chaque fois en augmentant la limite
    """
    metrics.start()
    
    initial_state = problem.get_initial_state()
    
    def state_to_tuple(state):
        """Convertit etat en tuple"""
        if isinstance(state, dict):
            items = sorted(state.items())
            return tuple((k, v) for k, v in items)
        elif hasattr(state, 'flatten'):
            return tuple(state.flatten())
        else:
            return tuple(state)
    
    def depth_limited_search(state, path, depth_limit, visited):
        """DFS mais avec une limite de profondeur"""
        # but trouve
        if problem.is_goal(state):
            return path, True
        
        # limite atteinte
        if len(path) >= depth_limit:
            return None, False
        
        state_key = state_to_tuple(state)
        
        # deja visite
        if state_key in visited:
            return None, False
        
        visited.add(state_key)
        metrics.increment_visited()
        
        # essayer tous les successeurs
        for successor, action, cost in problem.get_successors(state):
            result, success = depth_limited_search(
                successor,
                path + [action],
                depth_limit,
                visited
            )
            if success:
                return result, True
        
        return None, False
    
    # On augmente la profondeur petit a petit
    for depth in range(max_depth):
        visited = set()
        solution, success = depth_limited_search(initial_state, [], depth, visited)
        metrics.update_stored(len(visited))
        
        if success:
            final_metrics = metrics.stop(len(solution), True)
            return solution, True
    
    # rien trouve
    final_metrics = metrics.stop(0, False)
    return None, False
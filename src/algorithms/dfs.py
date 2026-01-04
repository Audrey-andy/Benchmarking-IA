"""
DFS - Depth First Search
Recherche en profondeur, on va au fond avant de revenir
"""

def dfs(problem, metrics, max_depth=50):
    """
    DFS avec limite de profondeur
    Sinon ca peut partir dans des boucles infinies
    """
    metrics.start()
    
    initial_state = problem.get_initial_state()
    
    def state_to_tuple(state):
        """Convertit etat en tuple pour le set"""
        if isinstance(state, dict):
            items = sorted(state.items())
            return tuple((k, v) for k, v in items)
        elif hasattr(state, 'flatten'):
            return tuple(state.flatten())
        else:
            return tuple(state)
    
    def dfs_recursive(state, path, explored, depth):
        """Fonction recursive pour DFS"""
        # trop profond ? on arrete
        if depth > max_depth:
            return None, False
        
        state_key = state_to_tuple(state)
        
        # deja visite
        if state_key in explored:
            return None, False
        
        explored.add(state_key)
        metrics.increment_visited()
        metrics.update_stored(len(explored))
        
        # but trouve !
        if problem.is_goal(state):
            return path, True
        
        # essayer tous les successeurs
        for successor, action, cost in problem.get_successors(state):
            result, success = dfs_recursive(
                successor, 
                path + [action], 
                explored, 
                depth + 1
            )
            if success:
                return result, True
        
        return None, False
    
    explored = set()
    solution, success = dfs_recursive(initial_state, [], explored, 0)
    
    final_metrics = metrics.stop(
        len(solution) if solution else 0,
        success
    )
    
    return solution, success
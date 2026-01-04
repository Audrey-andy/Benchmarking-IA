from abc import ABC, abstractmethod
from typing import List, Any, Tuple

class Problem(ABC):
    """Interface pour tous les problèmes"""
    
    @abstractmethod
    def get_initial_state(self) -> Any:
        """Retourne l'état initial"""
        pass
    
    @abstractmethod
    def is_goal(self, state: Any) -> bool:
        """Vérifie si l'état est un état but"""
        pass
    
    @abstractmethod
    def get_successors(self, state: Any) -> List[Tuple[Any, str, float]]:
        """Retourne les successeurs (état, action, coût)"""
        pass
    
    @abstractmethod
    def heuristic(self, state: Any) -> float:
        """Fonction heuristique pour A* et IDA*"""
        pass
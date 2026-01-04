import time
import psutil
import tracemalloc
from dataclasses import dataclass

@dataclass
class PerformanceMetrics:
    """Stocke les métriques de performance"""
    time_seconds: float
    memory_mb: float
    nodes_visited: int
    nodes_stored: int
    solution_length: int
    solution_found: bool
    
class MetricsCollector:
    """Collecte les métriques pendant l'exécution"""
    
    def __init__(self):
        self.start_time = None
        self.nodes_visited = 0
        self.max_nodes_stored = 0
        
    def start(self):
        """Démarre la mesure"""
        tracemalloc.start()
        self.start_time = time.time()
        
    def stop(self, solution_length: int, solution_found: bool) -> PerformanceMetrics:
        """Arrête la mesure et retourne les métriques"""
        time_elapsed = time.time() - self.start_time
        current, peak = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        
        return PerformanceMetrics(
            time_seconds=time_elapsed,
            memory_mb=peak / 1024 / 1024,
            nodes_visited=self.nodes_visited,
            nodes_stored=self.max_nodes_stored,
            solution_length=solution_length,
            solution_found=solution_found
        )
    
    def increment_visited(self):
        self.nodes_visited += 1
        
    def update_stored(self, current_stored: int):
        if current_stored > self.max_nodes_stored:
            self.max_nodes_stored = current_stored
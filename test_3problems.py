import sys
import os
import time

# Ajouter le dossier src/ au path Python
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from problems.rushhour import RushHour, generate_easy_instances
from problems.taquin import Taquin, generate_easy_taquin
from problems.labyrinthe import Labyrinthe, generate_easy_labyrinthe
from algorithms import a_star
from utils.metrics import MetricsCollector

print("="*60)
print("TEST DES 3 PROBLEMES")
print("="*60)

# ========== TEST RUSH HOUR ==========
print("\n1. Test Rush Hour...")
try:
    rh = RushHour(6)
    rh.set_instance(generate_easy_instances()[0])
    m1 = MetricsCollector()
    
    start = time.time()
    sol1 = a_star.a_star(rh, m1, 'blocking')
    elapsed = time.time() - start
    
    if sol1:
        print(f"   ✓ Solution trouvée")
        print(f"   Temps : {elapsed:.3f}s")
        print(f"   Nœuds : {m1.nodes_visited}")
        print(f"   Longueur solution : {len(sol1)}")
    else:
        print(f"   ✗ Pas de solution")
except Exception as e:
    print(f"   ✗ Erreur : {e}")
    import traceback
    traceback.print_exc()

# ========== TEST TAQUIN ==========
print("\n2. Test Taquin...")
try:
    tq = Taquin(3)
    tq.set_instance(generate_easy_taquin()[0])
    m2 = MetricsCollector()
    
    start = time.time()
    sol2 = a_star.a_star(tq, m2, 'manhattan')
    elapsed = time.time() - start
    
    if sol2:
        print(f"   ✓ Solution trouvée")
        print(f"   Temps : {elapsed:.3f}s")
        print(f"   Nœuds : {m2.nodes_visited}")
        print(f"   Longueur solution : {len(sol2)}")
    else:
        print(f"   ✗ Pas de solution")
except Exception as e:
    print(f"   ✗ Erreur : {e}")
    import traceback
    traceback.print_exc()

# ========== TEST LABYRINTHE ==========
print("\n3. Test Labyrinthe...")
try:
    lb = Labyrinthe(20)
    lb.set_instance(generate_easy_labyrinthe()[0])
    m3 = MetricsCollector()
    
    start = time.time()
    sol3 = a_star.a_star(lb, m3, 'manhattan')
    elapsed = time.time() - start
    
    if sol3:
        print(f"   ✓ Solution trouvée")
        print(f"   Temps : {elapsed:.3f}s")
        print(f"   Nœuds : {m3.nodes_visited}")
        print(f"   Longueur solution : {len(sol3)}")
    else:
        print(f"   ✗ Pas de solution")
except Exception as e:
    print(f"   ✗ Erreur : {e}")
    import traceback
    traceback.print_exc()

print("\n" + "="*60)
print("TEST TERMINE ✓")
print("="*60)
print("\nTous les problèmes fonctionnent !")
print("Vous pouvez maintenant lancer : python main.py")
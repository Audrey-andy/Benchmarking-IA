"""
Projet de benchmarking - Algorithmes de recherche
Comparaison de differents algos sur des problèmes différents
"""

import sys
import os
import time
from datetime import datetime
import traceback

# ajouter src au path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

print("\n" + "="*80)
print("     BENCHMARKING D'ALGORITHMES DE RECHERCHE ")
print("="*80)
print(f"Demarrage : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("="*80 + "\n")


def verify_environment():
    """Verifie que tout est installe et pret"""
    print("\n" + "="*80)
    print("ETAPE 1 : VERIFICATION ENVIRONNEMENT")
    print("="*80 + "\n")
    
    all_ok = True
    
    # verifier les packages
    print("Verification des packages Python...")
    packages = {
        'numpy': 'NumPy',
        'pandas': 'Pandas',
        'matplotlib': 'Matplotlib',
        'seaborn': 'Seaborn',
        'psutil': 'Psutil',
        'scipy': 'SciPy'
    }
    
    for pkg, name in packages.items():
        try:
            __import__(pkg)
            print(f"   OK {name:20s}")
        except ImportError:
            print(f"   MANQUE {name:20s}")
            all_ok = False
    
    if not all_ok:
        print("\nIl manque des packages !")
        print("Installez avec : pip install numpy pandas matplotlib seaborn psutil scipy")
        return False
    
    # verifier la structure des dossiers
    print("\nVerification de la structure...")
    folders = [
        'src', 'src/algorithms', 'src/problems', 'src/utils',
        'data', 'data/results', 'data/results/analysis'
    ]
    
    for folder in folders:
        if not os.path.exists(folder):
            print(f"   Creation de {folder}...")
            os.makedirs(folder, exist_ok=True)
        print(f"   OK {folder}")
    
    # verifier les fichiers essentiels
    print("\nVerification des fichiers...")
    files = {
        'src/problems/rushhour.py': 'Rush Hour',
        'src/problems/taquin.py': 'Taquin',
        'src/problems/labyrinthe.py': 'Labyrinthe',
        'src/algorithms/bfs.py': 'BFS',
        'src/algorithms/a_star.py': 'A*',
        'src/utils/metrics.py': 'Metriques',
    }
    
    for filepath, name in files.items():
        if os.path.exists(filepath):
            print(f"   OK {name:20s}")
        else:
            print(f"   MANQUE {name:20s}")
            all_ok = False
    
    print("\n" + "="*80)
    if all_ok:
        print("Environnement pret !")
    else:
        print("Environnement incomplet - verifiez les fichiers manquants")
    print("="*80)
    
    return all_ok


def run_quick_tests():
    """Teste rapidement que les algos marchent"""
    print("\n" + "="*80)
    print("ETAPE 2 : TESTS UNITAIRES RAPIDES")
    print("="*80 + "\n")
    
    try:
        from problems.rushhour import RushHour
        from algorithms import bfs, a_star
        from utils.metrics import MetricsCollector
        
        #print("Test 1 : BFS sur Rush Hour facile...")

        # instance simple - rouge bouge d'1 case
        puzzle = RushHour(grid_size=6)
        puzzle.set_instance([
            ('R', 'H', (2, 3), 2),  # doit bouger 1 case a droite
        ])

        metrics = MetricsCollector()
        solution, success = bfs.bfs(puzzle, metrics)
        final = metrics.stop(len(solution) if solution else 0, success)

        if success:
            print(f"   BFS fonctionne ! Solution en {len(solution)} mouvement(s)")
            print(f"   Temps : {final.time_seconds:.4f}s\n")
        else:
            print("   BFS a echoue")
            return False
        
        #print("Test 2 : A* sur Rush Hour moyen...")

        # instance un peu plus compliquee
        puzzle2 = RushHour(grid_size=6)
        puzzle2.set_instance([
            ('R', 'H', (2, 1), 2),  # rouge doit bouger 3 cases
            ('A', 'V', (0, 4), 2),  # un bloquant
        ])

        metrics2 = MetricsCollector()
        solution2, success2 = a_star.a_star(puzzle2, metrics2, 'blocking')
        final2 = metrics2.stop(len(solution2) if solution2 else 0, success2)

        if success2:
            print(f"   A* fonctionne ! Solution en {len(solution2)} mouvement(s)")
            print(f"   Temps : {final2.time_seconds:.4f}s")
            print(f"   Noeuds visites : {final2.nodes_visited}\n")
        else:
            print("   A* a echoue")
            return False
        
        print("="*80)
        print("TESTS UNITAIRES REUSSIS - Les algorithmes fonctionnent !")
        print("="*80)
        
        return True
        
    except Exception as e:
        print(f"\nERREUR lors des tests : {e}")
        traceback.print_exc()
        return False


def run_comprehensive_benchmark():
    """Lance le benchmark sur Rush Hour, Taquin et Labyrinthe"""
    print("\n" + "="*80)
    print("ETAPE 3 : BENCHMARK COMPLET (3 PROBLEMES)")
    print("="*80 + "\n")
    
    try:
        import numpy as np
        import pandas as pd
        import threading
        
        # ========== IMPORTS DES 3 PROBLEMES ==========
        
        # Rush Hour
        from problems.rushhour import (RushHour, generate_easy_instances, 
                                       generate_medium_instances, 
                                       generate_hard_instances, 
                                       generate_expert_instances)
        
        # Taquin
        from problems.taquin import (Taquin, generate_easy_taquin,
                                     generate_medium_taquin, 
                                     generate_hard_taquin,
                                     generate_expert_taquin)
        
        # Labyrinthe
        from problems.labyrinthe import (Labyrinthe, 
                                         generate_easy_labyrinthe,
                                         generate_medium_labyrinthe, 
                                         generate_hard_labyrinthe,
                                         generate_expert_labyrinthe)
        
        from algorithms import bfs, dfs, iterative_deepening, a_star, ida_star
        from utils.metrics import MetricsCollector
        
        print("Configuration du benchmark...")
        
        TIMEOUT_SECONDS = 30
        
        # ========== FONCTIONS WRAPPER POUR ALGORITHMES ==========
        
        def run_bfs(prob, met, heur=None):
            return bfs.bfs(prob, met)
        
        def run_dfs(prob, met, heur=None):
            return dfs.dfs(prob, met, max_depth=50)
        
        def run_id(prob, met, heur=None):
            return iterative_deepening.iterative_deepening(prob, met)
        
        def run_astar(prob, met, heur):
            return a_star.a_star(prob, met, heur)
        
        def run_idastar(prob, met, heur):
            return ida_star.ida_star(prob, met, heur)
        
        results = []
        start_time = time.time()
        
        # ========== CONFIGURATION DES 3 PROBLEMES ==========
        
        problems_config = {
            'rushhour': {
                'class': RushHour,
                'grid_size': 6,
                'levels': ['easy', 'medium', 'hard', 'expert'],
                'instances': {
                    'easy': generate_easy_instances(),
                    'medium': generate_medium_instances(),
                    'hard': generate_hard_instances(),
                    'expert': generate_expert_instances()
                },
                'algorithms': [
                    ('BFS', run_bfs, None),
                    ('DFS_50', run_dfs, None),
                    ('ID', run_id, None),
                    ('A*_Blocking', run_astar, 'blocking'),
                    ('A*_Distance', run_astar, 'distance'),
                    ('IDA*_Blocking', run_idastar, 'blocking'),
                ]
            },
            'taquin': {
                'class': Taquin,
                'grid_size': 3,  # 3x3 = 8-puzzle
                'levels': ['easy', 'medium', 'hard', 'expert'],
                'instances': {
                    'easy': generate_easy_taquin(),
                    'medium': generate_medium_taquin(),
                    'hard': generate_hard_taquin(),
                    'expert': generate_expert_taquin()
                },
                'algorithms': [
                    ('BFS', run_bfs, None),
                    ('DFS_50', run_dfs, None),
                    ('ID', run_id, None),
                    ('A*_Manhattan', run_astar, 'manhattan'),
                    ('A*_Misplaced', run_astar, 'misplaced'),
                    ('IDA*_Manhattan', run_idastar, 'manhattan'),
                ]
            },
            'labyrinthe': {
                'class': Labyrinthe,
                'grid_size': 20,
                'levels': ['easy', 'medium', 'hard', 'expert'],
                'instances': {
                    'easy': generate_easy_labyrinthe(),
                    'medium': generate_medium_labyrinthe(),
                    'hard': generate_hard_labyrinthe(),
                    'expert': generate_expert_labyrinthe()
                },
                'algorithms': [
                    ('BFS', run_bfs, None),
                    ('DFS_50', run_dfs, None),
                    ('ID', run_id, None),
                    ('A*_Manhattan', run_astar, 'manhattan'),
                    ('A*_Euclidean', run_astar, 'euclidean'),
                    ('IDA*_Manhattan', run_idastar, 'manhattan'),
                ]
            }
        }
        
        # ========== BOUCLE PRINCIPALE SUR LES 3 PROBLEMES ==========
        
        for problem_name, config in problems_config.items():
            print(f"\n{'='*80}")
            print(f"  PROBLEME : {problem_name.upper()}")
            print(f"{'='*80}")
            
            ProblemClass = config['class']
            grid_size = config['grid_size']
            levels = config['levels']
            instances_dict = config['instances']
            algorithms = config['algorithms']
            
            for level in levels:
                print(f"\n  Niveau : {level}")
                instances = instances_dict[level]
                
                for instance_num, instance_config in enumerate(instances):
                    puzzle = ProblemClass(grid_size=grid_size)
                    puzzle.set_instance(instance_config)
                    
                    print(f"  Instance {instance_num + 1}/{len(instances)}: ", 
                          end="", flush=True)
                    
                    for algo_name, algo_func, heuristic in algorithms:
                        metrics = MetricsCollector()
                        
                        # container pour le thread
                        result_container = {'solution': None, 'finished': False}
                        
                        def run_algo_with_timeout():
                            try:
                                metrics.start()  # Démarrer les métriques
                                sol = algo_func(puzzle, metrics, heuristic)
                                result_container['solution'] = sol
                                result_container['finished'] = True
                            except Exception as e:
                                result_container['finished'] = True
                        
                        # execute l'algo dans un thread
                        thread = threading.Thread(target=run_algo_with_timeout)
                        thread.daemon = True
                        thread.start()
                        thread.join(timeout=TIMEOUT_SECONDS)
                        
                        # verification si termine
                        solution = None
                        perf = None
                        
                        try:
                            if not result_container['finished']:
                                status = 'TIMEOUT'
                                print("F", end="", flush=True)
                                perf = metrics.stop(0, False)
                            else:
                                solution = result_container['solution']
                                if solution is not None:
                                    status = 'OK'
                                    print("✓", end="", flush=True)
                                    perf = metrics.stop(len(solution), True)
                                else:
                                    status = 'MANQUE'
                                    print("✗", end="", flush=True)
                                    perf = metrics.stop(0, False)
                        except:
                            # Si erreur dans metrics.stop(), créer des métriques par défaut
                            status = 'ERREUR'
                            print("✗", end="", flush=True)
                            from dataclasses import dataclass
                            @dataclass
                            class DefaultMetrics:
                                time_seconds: float = 0.0
                                memory_mb: float = 0.0
                                nodes_visited: int = 0
                                nodes_stored: int = 0
                                solution_length: int = 0
                                solution_found: bool = False
                            perf = DefaultMetrics()
                        
                        # sauvegarder resultats
                        results.append({
                            'problem': problem_name,
                            'problem_size': f"{grid_size}x{grid_size}",
                            'difficulty_level': level,
                            'instance': instance_num,
                            'algorithm': algo_name,
                            'heuristic': heuristic or 'N/A',
                            'status': status,
                            'time_seconds': perf.time_seconds,
                            'memory_mb': perf.memory_mb,
                            'nodes_visited': perf.nodes_visited,
                            'solution_length': perf.solution_length,
                            'success': 1 if status == 'OK' else 0
                        })
                    
                    print()  # nouvelle ligne apres chaque instance
        
        # ========== SAUVEGARDE DES RESULTATS ==========
        
        print("\n" + "="*80)
        print("Sauvegarde des resultats...")
        
        df = pd.DataFrame(results)
        
        output_dir = 'data/results'
        os.makedirs(output_dir, exist_ok=True)
        
        csv_path = os.path.join(output_dir, 'benchmark_results_3problems.csv')
        df.to_csv(csv_path, index=False)
        
        elapsed = time.time() - start_time
        print(f"\nBenchmark termine en {elapsed:.1f}s")
        print(f"Resultats sauvegardes : {csv_path}")
        print(f"Total tests : {len(results)}")
        
        # statistiques rapides
        print("\n" + "="*80)
        print("STATISTIQUES PAR PROBLEME")
        print("="*80)
        
        for prob in ['rushhour', 'taquin', 'labyrinthe']:
            prob_df = df[df['problem'] == prob]
            print(f"\n{prob.upper()} :")
            print(f"  Tests : {len(prob_df)}")
            print(f"  Succes : {prob_df['success'].sum()} / {len(prob_df)} "
                  f"({100*prob_df['success'].mean():.1f}%)")
            if prob_df['success'].sum() > 0:
                success_df = prob_df[prob_df['success'] == 1]
                print(f"  Temps moyen : {success_df['time_seconds'].mean():.3f}s")
                print(f"  Noeuds moyen : {success_df['nodes_visited'].mean():.0f}")
        
        return True, csv_path
        
    except Exception as e:
        print(f"\nERREUR lors du benchmark : {e}")
        import traceback
        traceback.print_exc()
        return False, None


def run_analysis_and_visualization(csv_path):
    """Génère les analyses et visualisations pour les 3 problèmes"""
    print("\n" + "="*80)
    print("ETAPE 4 : ANALYSES ET VISUALISATIONS")
    print("="*80 + "\n")
    
    try:
        import pandas as pd
        import matplotlib.pyplot as plt
        import seaborn as sns
        
        # Charger les données
        print("Chargement des donnees...")
        df = pd.read_csv(csv_path)
        
        # Détecter les problèmes
        problems = df['problem'].unique()
        print(f"Problemes detectes : {list(problems)}")
        print(f"Total tests : {len(df)}")
        
        # Créer le dossier de sortie
        output_dir = 'data/results/analysis'
        os.makedirs(output_dir, exist_ok=True)
        
        # ========== ANALYSES PAR PROBLÈME ==========
        print("\n" + "-"*80)
        print("GENERATION DES GRAPHIQUES PAR PROBLEME")
        print("-"*80)
        
        for problem in problems:
            print(f"\n{problem.upper()}:")
            problem_df = df[df['problem'] == problem]
            
            # Créer sous-dossier pour ce problème
            problem_dir = os.path.join(output_dir, problem)
            os.makedirs(problem_dir, exist_ok=True)
            
            # Filtrer les succès
            success_df = problem_df[problem_df['success'] == 1]
            
            if len(success_df) == 0:
                print(f"  Attention : Aucun succes pour {problem}, graphiques limites")
                continue
            
            # ===== 1. TEMPS D'EXÉCUTION =====
            try:
                plt.figure(figsize=(12, 6))
                avg_time = success_df.groupby('algorithm')['time_seconds'].mean().sort_values()
                std_time = success_df.groupby('algorithm')['time_seconds'].std()
                
                avg_time.plot(kind='bar', yerr=std_time, capsize=5, color='steelblue')
                plt.title(f"Temps d'execution moyen par algorithme - {problem.upper()}")
                plt.xlabel('Algorithme')
                plt.ylabel('Temps (secondes)')
                plt.xticks(rotation=45, ha='right')
                plt.grid(axis='y', alpha=0.3)
                plt.tight_layout()
                plt.savefig(os.path.join(problem_dir, '01_time_comparison.png'), dpi=300)
                plt.close()
                print("  OK Temps d'execution")
            except Exception as e:
                print(f"  ERREUR Temps : {e}")
            
            # ===== 2. MÉMOIRE =====
            try:
                plt.figure(figsize=(12, 6))
                avg_mem = success_df.groupby('algorithm')['memory_mb'].mean().sort_values()
                std_mem = success_df.groupby('algorithm')['memory_mb'].std()
                
                avg_mem.plot(kind='bar', yerr=std_mem, capsize=5, color='coral')
                plt.title(f"Utilisation memoire moyenne par algorithme - {problem.upper()}")
                plt.xlabel('Algorithme')
                plt.ylabel('Memoire (MB)')
                plt.xticks(rotation=45, ha='right')
                plt.grid(axis='y', alpha=0.3)
                plt.tight_layout()
                plt.savefig(os.path.join(problem_dir, '02_memory_comparison.png'), dpi=300)
                plt.close()
                print("  OK Memoire")
            except Exception as e:
                print(f"  ERREUR Memoire : {e}")
            
            # ===== 3. NŒUDS VISITÉS (échelle log) =====
            try:
                plt.figure(figsize=(12, 6))
                avg_nodes = success_df.groupby('algorithm')['nodes_visited'].mean().sort_values()
                std_nodes = success_df.groupby('algorithm')['nodes_visited'].std()
                
                avg_nodes.plot(kind='bar', yerr=std_nodes, capsize=5, color='lightgreen')
                plt.title(f"Noeuds visites moyens par algorithme - {problem.upper()}")
                plt.xlabel('Algorithme')
                plt.ylabel('Nombre de noeuds (echelle log)')
                plt.yscale('log')
                plt.xticks(rotation=45, ha='right')
                plt.grid(axis='y', alpha=0.3)
                plt.tight_layout()
                plt.savefig(os.path.join(problem_dir, '03_nodes_visited.png'), dpi=300)
                plt.close()
                print("  OK Noeuds visites")
            except Exception as e:
                print(f"  ERREUR Noeuds : {e}")
            
            # ===== 4. IMPACT DIFFICULTÉ =====
            try:
                plt.figure(figsize=(12, 6))
                
                # Filtrer les algos principaux pour clarté
                main_algos = success_df['algorithm'].value_counts().head(4).index
                filtered_df = success_df[success_df['algorithm'].isin(main_algos)]
                
                for algo in main_algos:
                    algo_df = filtered_df[filtered_df['algorithm'] == algo]
                    avg_by_level = algo_df.groupby('difficulty_level')['time_seconds'].mean()
                    plt.plot(avg_by_level.index, avg_by_level.values, marker='o', label=algo)
                
                plt.title(f"Impact de la difficulte - {problem.upper()}")
                plt.xlabel('Niveau de difficulte')
                plt.ylabel('Temps (secondes)')
                plt.legend()
                plt.grid(True, alpha=0.3)
                plt.tight_layout()
                plt.savefig(os.path.join(problem_dir, '04_difficulty_impact.png'), dpi=300)
                plt.close()
                print("  OK Impact difficulte")
            except Exception as e:
                print(f"  ERREUR Difficulte : {e}")
            
            # ===== 5. TAUX DE SUCCÈS =====
            try:
                plt.figure(figsize=(12, 6))
                success_rate = problem_df.groupby('algorithm')['success'].mean() * 100
                success_rate = success_rate.sort_values(ascending=False)
                
                success_rate.plot(kind='bar', color='skyblue')
                plt.title(f"Taux de succes par algorithme - {problem.upper()}")
                plt.xlabel('Algorithme')
                plt.ylabel('Taux de succes (%)')
                plt.ylim(0, 105)
                plt.xticks(rotation=45, ha='right')
                plt.grid(axis='y', alpha=0.3)
                plt.axhline(y=100, color='green', linestyle='--', alpha=0.5, label='100%')
                plt.tight_layout()
                plt.savefig(os.path.join(problem_dir, '07_success_rate.png'), dpi=300)
                plt.close()
                print("  OK Taux de succes")
            except Exception as e:
                print(f"  ERREUR Taux succes : {e}")
        
        # ========== TABLEAU RÉCAPITULATIF ==========
        print("\n" + "-"*80)
        print("GENERATION DU TABLEAU RECAPITULATIF")
        print("-"*80)
        
        try:
            summary_data = []
            
            for problem in problems:
                problem_df = df[df['problem'] == problem]
                success_df = problem_df[problem_df['success'] == 1]
                
                if len(success_df) > 0:
                    for algo in problem_df['algorithm'].unique():
                        algo_df = problem_df[problem_df['algorithm'] == algo]
                        algo_success = algo_df[algo_df['success'] == 1]
                        
                        if len(algo_success) > 0:
                            summary_data.append({
                                'Probleme': problem,
                                'Algorithme': algo,
                                'Temps_moyen_s': algo_success['time_seconds'].mean(),
                                'Memoire_moyenne_MB': algo_success['memory_mb'].mean(),
                                'Noeuds_moyens': algo_success['nodes_visited'].mean(),
                                'Longueur_solution': algo_success['solution_length'].mean(),
                                'Taux_succes_%': (algo_df['success'].sum() / len(algo_df)) * 100
                            })
            
            summary_df = pd.DataFrame(summary_data)
            summary_path = os.path.join(output_dir, 'summary_table.csv')
            summary_df.to_csv(summary_path, index=False)
            print(f"  OK Tableau recapitulatif sauvegarde")
        except Exception as e:
            print(f"  ERREUR Tableau : {e}")
        
        print("\n" + "="*80)
        print("ANALYSES TERMINEES")
        print("="*80)
        print(f"\nGraphiques sauvegardes dans : {output_dir}/")
        print(f"  - {output_dir}/rushhour/")
        print(f"  - {output_dir}/taquin/")
        print(f"  - {output_dir}/labyrinthe/")
        
        return True
        
    except Exception as e:
        print(f"\nERREUR lors de l'analyse : {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Fonction principale - lance tout"""
    
    overall_start = time.time()
    
    # etape 1: verification
    if not verify_environment():
        print("\nARRET : Environnement pas pret")
        print("Corrigez les erreurs ci-dessus et relancez")
        return False
    
    input("\nAppuyez sur Entree pour continuer vers les tests unitaires...")
    
    # etape 2: tests
    if not run_quick_tests():
        print("\nARRET : Les tests unitaires ont echoue")
        print("Verifiez votre implementation")
        response = input("\nContinuer quand meme ? (o/n) : ")
        if response.lower() != 'o':
            return False
    
    input("\nAppuyez sur Entree pour lancer le benchmark complet...")
    
    # etape 3: benchmark
    success, results_file = run_comprehensive_benchmark()
    if not success:
        print("\nARRET : Le benchmark a echoue")
        return False
    
    input("\nAppuyez sur Entree pour generer les analyses et visualisations...")
    
    # etape 4: analyse
    if not run_analysis_and_visualization(results_file):
        print("\nAttention : L'analyse a rencontre des erreurs")
    
    # resume final
    overall_elapsed = time.time() - overall_start
    
    print(f"\nTemps total d'execution : {overall_elapsed:.1f} secondes ({overall_elapsed/60:.1f} minutes)")
    print(f"Heure de fin : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    
    print("\n" + "-"*80)
    print("FICHIERS GENERES :")
    print("-"*80)
    print("   Resultats bruts         : data/results/benchmark_results.csv")
    print("   Tableau recapitulatif   : data/results/analysis/summary_table.csv")
    print("   Graphiques (7 fichiers) : data/results/analysis/*.png")
    print("-"*80)
    
    return True


# point d'entree
if __name__ == "__main__":
    try:
        success = main()
        sys.exit(0 if success else 1)
    except KeyboardInterrupt:
        print("\n\nProgramme interrompu par l'utilisateur (Ctrl+C)")
        sys.exit(1)
    except Exception as e:
        print(f"\nERREUR FATALE : {e}")
        traceback.print_exc()
        sys.exit(1)
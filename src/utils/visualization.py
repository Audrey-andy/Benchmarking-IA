def generate_all_visualizations(csv_path='data/results/benchmark_results_3problems.csv'):
    """Génère toutes les visualisations pour les 3 problèmes"""
    
    print("="*80)
    print("GÉNÉRATION DES VISUALISATIONS")
    print("="*80)
    
    # Charger les données
    df = pd.read_csv(csv_path)
    problems = df['problem'].unique()
    
    print(f"\nProblèmes détectés : {list(problems)}")
    print(f"Total de tests : {len(df)}")
    
    # Créer dossier principal
    base_output_dir = 'data/results/analysis'
    os.makedirs(base_output_dir, exist_ok=True)
    
    # 1. Graphiques par problème
    print("\n" + "="*80)
    print("1. GRAPHIQUES PAR PROBLÈME")
    print("="*80)
    
    for problem in problems:
        print(f"\n{problem.upper()}:")
        problem_df = df[df['problem'] == problem]
        
        # Créer sous-dossier
        output_dir = os.path.join(base_output_dir, problem)
        os.makedirs(output_dir, exist_ok=True)
        
        # Générer tous les graphiques
        try:
            plot_time_comparison(problem_df, output_dir, problem)
            plot_memory_comparison(problem_df, output_dir, problem)
            plot_nodes_visited(problem_df, output_dir, problem)
            plot_difficulty_impact(problem_df, output_dir, problem)
            plot_success_rate(problem_df, output_dir, problem)
        except Exception as e:
            print(f"  ✗ Erreur pour {problem} : {e}")
    
    # 2. Graphiques comparatifs entre problèmes
    print("\n" + "="*80)
    print("2. COMPARAISONS ENTRE PROBLÈMES")
    print("="*80)
    
    try:
        plot_cross_problem_comparison(df, base_output_dir)
    except Exception as e:
        print(f"  ✗ Erreur comparaison : {e}")
    
    print("\n" + "="*80)
    print("VISUALISATIONS TERMINÉES")
    print("="*80)
    print(f"\nGraphiques sauvegardés dans : {base_output_dir}/")
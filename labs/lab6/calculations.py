def calculate_lab6(data):
    goal = data.get('goal', '')
    objects = data.get('objects', [])
    parameters = data.get('parameters', [])
    experts = data.get('experts', [])
    
    steps = []
    
    objects_rank_sum = {obj: 0 for obj in objects}
    
    expert_results = []
    
    for e_idx, expert in enumerate(experts):
        weights = expert['weights']
        matrix = expert['matrix']
        
        steps.append(f"--- Експерт {e_idx + 1} ---")
        
        scores = []
        
        for i, obj in enumerate(objects):
            obj_scores = matrix[i]
            total_score = 0
            step_parts = []
            
            for j, score in enumerate(obj_scores):
                weight = weights[j]
                weighted_score = score * weight
                total_score += weighted_score
                step_parts.append(f"({score} * {weight})")
                
            formula = f"{obj}: Score = " + " + ".join(step_parts) + f" = {round(total_score, 3)}"
            steps.append(formula)
            
            scores.append({
                "object": obj,
                "score": round(total_score, 3)
            })
            
        scores.sort(key=lambda x: x['score'], reverse=True)
        
        ranked_scores = []
        for rank, item in enumerate(scores):
            actual_rank = rank + 1
            item['rank'] = actual_rank
            objects_rank_sum[item['object']] += actual_rank
            ranked_scores.append(item)
            
        expert_results.append({
            "expert_index": e_idx + 1,
            "weights": weights,
            "matrix": matrix,
            "ranked_scores": ranked_scores
        })
        
    steps.append("--- Загальне ранжування за методом суми місць ---")
    
    final_results = []
    for obj in objects:
        sum_of_ranks = objects_rank_sum[obj]
        final_results.append({
            "object": obj,
            "sum_of_ranks": sum_of_ranks
        })
        steps.append(f"{obj}: Сума місць від усіх експертів = {sum_of_ranks}")
        
    final_results.sort(key=lambda x: x['sum_of_ranks'])
    
    for index, res in enumerate(final_results):
        res['final_rank'] = index + 1
        steps.append(f"Фінальне місце {index + 1}: {res['object']} (Сума: {res['sum_of_ranks']})")
        
    return {
        "goal": goal,
        "parameters": parameters,
        "experts": expert_results,
        "final_results": final_results,
        "steps": steps
    }
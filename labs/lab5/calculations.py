def calculate_condorcet(matrix):
    candidates = set()
    for item in matrix:
        for cand in item['ranking']:
            candidates.add(cand)
    candidates = sorted(list(candidates))
    
    steps = []
    
    pairs = []
    for i in range(len(candidates)):
        for j in range(i + 1, len(candidates)):
            pairs.append((candidates[i], candidates[j]))
            
    pair_results = {}
    wins = {cand: 0 for cand in candidates}
    
    for c1, c2 in pairs:
        votes_c1 = 0
        votes_c2 = 0
        
        for item in matrix:
            ranking = item['ranking']
            count = item['votes']
            
            if ranking.index(c1) < ranking.index(c2):
                votes_c1 += count
            else:
                votes_c2 += count
                
        pair_results[(c1, c2)] = (votes_c1, votes_c2)
        
        if votes_c1 > votes_c2:
            wins[c1] += 1
            step = f"Пара {c1} - {c2}: {votes_c1} > {votes_c2}. Перемагає {c1}."
        elif votes_c2 > votes_c1:
            wins[c2] += 1
            step = f"Пара {c1} - {c2}: {votes_c1} < {votes_c2}. Перемагає {c2}."
        else:
            step = f"Пара {c1} - {c2}: {votes_c1} = {votes_c2}. Нічия."
            
        steps.append(step)
        
    winner = None
    for cand, win_cnt in wins.items():
        if win_cnt == len(candidates) - 1:
            winner = cand
            break
            
    if winner:
        steps.append(f"Кандидат {winner} переміг усіх інших ({len(candidates) - 1} перемог).")
    else:
        steps.append(f"Немає єдиного переможця (парадокс Кондорсе).")
        winner = "Не визначено"
        
    return {
        "winner": winner,
        "steps": steps,
        "wins": wins
    }


def calculate_borda(matrix):
    candidates = set()
    for item in matrix:
        for cand in item['ranking']:
            candidates.add(cand)
    candidates = sorted(list(candidates))
    
    steps = []
    scores = {cand: 0 for cand in candidates}
    
    num_candidates = len(candidates)
    
    for item in matrix:
        ranking = item['ranking']
        count = item['votes']
        
        step_parts = []
        for idx, cand in enumerate(ranking):
            points = num_candidates - idx
            earned = points * count
            scores[cand] += earned
            step_parts.append(f"{cand}: {points}*{count}={earned}")
            
        steps.append(f"Голоси ({count}): " + ", ".join(step_parts))
        
    final_steps = []
    for cand in candidates:
        final_steps.append(f"Кандидат {cand}: {scores[cand]} балів")
        
    steps.append("Загальні бали: " + " | ".join(final_steps))
    
    max_score = max(scores.values())
    winners = [cand for cand, score in scores.items() if score == max_score]
    
    winner_str = ", ".join(winners)
    steps.append(f"Переможець за методом Борда: {winner_str} з {max_score} балами.")
    
    return {
        "winner": winner_str,
        "scores": scores,
        "steps": steps
    }


def calculate_lab5(matrix):
    condorcet_res = calculate_condorcet(matrix)
    borda_res = calculate_borda(matrix)
    
    return {
        "condorcet": condorcet_res,
        "borda": borda_res,
        "matrix": matrix
    }

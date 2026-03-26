from typing import List, Dict

def wald_criterion(matrix: List[List[float]]) -> Dict:
    steps = []
    row_mins = []

    for i, row in enumerate(matrix):
        min_val = min(row)
        row_mins.append(min_val)
        steps.append(f"min(K{i+1}) = {min_val}")

    best_value = max(row_mins)
    best_index = row_mins.index(best_value)

    steps.append(f"max({row_mins}) = {best_value}")

    return {
        "criterion": "Вальда (Maximin)",
        "steps": steps,
        "values": row_mins,
        "best_strategy": best_index + 1,
        "best_value": best_value
    }


def laplace_criterion(matrix: List[List[float]]) -> Dict:
    steps = []
    averages = []

    for i, row in enumerate(matrix):
        avg = sum(row) / len(row)
        averages.append(avg)
        steps.append(f"avg(K{i+1}) = {avg:.2f}")

    best_value = max(averages)
    best_index = averages.index(best_value)

    return {
        "criterion": "Лапласа",
        "steps": steps,
        "values": averages,
        "best_strategy": best_index + 1,
        "best_value": best_value
    }


def hurwicz_criterion(matrix: List[List[float]], alpha: float) -> Dict:
    steps = []
    results = []

    for i, row in enumerate(matrix):
        min_val = min(row)
        max_val = max(row)
        value = alpha * max_val + (1 - alpha) * min_val

        results.append(value)
        steps.append(
            f"K{i+1}: {alpha}*{max_val} + {1-alpha}*{min_val} = {value:.2f}"
        )

    best_value = max(results)
    best_index = results.index(best_value)

    return {
        "criterion": f"Гурвіца (α={alpha})",
        "steps": steps,
        "values": results,
        "best_strategy": best_index + 1,
        "best_value": best_value
    }


def savage_criterion(matrix: List[List[float]]) -> Dict:
    steps = []

    col_max = [max(col) for col in zip(*matrix)]
    steps.append(f"Column max values: {col_max}")

    regret_matrix = []

    for i, row in enumerate(matrix):
        regrets = []
        for j in range(len(row)):
            regret = col_max[j] - row[j]
            regrets.append(regret)
        regret_matrix.append(regrets)

        steps.append(f"Regret K{i+1}: {regrets}")

    row_max_regrets = [max(row) for row in regret_matrix]

    best_value = min(row_max_regrets)
    best_index = row_max_regrets.index(best_value)

    return {
        "criterion": "Севіджа (Minimax Regret)",
        "steps": steps,
        "regret_matrix": regret_matrix,
        "values": row_max_regrets,
        "best_strategy": best_index + 1,
        "best_value": best_value
    }

def sevidzh_minmax_criterion(matrix: List[List[float]]) -> Dict:
    steps = []
    row_maxs = []

    for i, row in enumerate(matrix):
        max_val = max(row)
        row_maxs.append(max_val)
        steps.append(f"max(K{i+1}) = {max_val}")

    best_value = min(row_maxs)
    best_index = row_maxs.index(best_value)

    steps.append(f"min({row_maxs}) = {best_value}")

    return {
        "criterion": "Севіджа (min-max)",
        "steps": steps,
        "values": row_maxs,
        "best_strategy": best_index + 1,
        "best_value": best_value
    }

def run_all_criteria(matrix: List[List[float]], alpha: float = 0.5) -> Dict:
    return {
        "wald": wald_criterion(matrix),
        "laplace": laplace_criterion(matrix),
        "hurwicz": hurwicz_criterion(matrix, alpha),
        "savage": savage_criterion(matrix),
    }
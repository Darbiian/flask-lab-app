def bayes_laplace(matrix, probabilities):
    results = []
    steps = []
    for i, row in enumerate(matrix):
        value = sum(p * a for p, a in zip(probabilities, row))
        results.append(round(value, 2))
        step_str = " + ".join([f"{p}*{a}" for p, a in zip(probabilities, row)])
        steps.append(f"K{i+1}: {step_str} = {value:.2f}")
    return results, steps

def hodges_lehmann(matrix, probabilities, alpha=0.5):
    bayes_values, _ = bayes_laplace(matrix, probabilities)
    results = []
    steps = []

    for i, (row, bayes) in enumerate(zip(matrix, bayes_values)):
        wald = min(row)
        value = alpha * bayes + (1 - alpha) * wald
        results.append(round(value, 2))
        steps.append(f"K{i+1}: {alpha}*{bayes:.2f} + {1-alpha}*{wald} = {value:.2f}")

    return results, steps

def germeier(matrix, probabilities):
    results = []
    steps = []

    for i, row in enumerate(matrix):
        weighted = [p * a for p, a in zip(probabilities, row)]
        min_weighted = min(weighted)
        results.append(round(min_weighted, 2))
        weighted_str = ", ".join([f"{p}*{a}={p*a:.2f}" for p, a in zip(probabilities, row)])
        steps.append(f"K{i+1}: min({weighted_str}) = {min_weighted:.2f}")

    return results, steps

def calculate_all(matrix, probabilities=None, alpha=0.5):
    if probabilities is None:
        probabilities = [0.5, 0.3, 0.2]
        
    bayes, bayes_steps = bayes_laplace(matrix, probabilities)
    hodges, hodges_steps = hodges_lehmann(matrix, probabilities, alpha)
    ger, ger_steps = germeier(matrix, probabilities)

    return {
        "bayes": bayes,
        "bayes_steps": bayes_steps,
        "hodges": hodges,
        "hodges_steps": hodges_steps,
        "germeier": ger,
        "germeier_steps": ger_steps,
        "best_bayes": bayes.index(max(bayes)),
        "best_hodges": hodges.index(max(hodges)),
        "best_germeier": ger.index(max(ger)),
    }

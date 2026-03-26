def calculate_expected_value(value1, prob1, value2, prob2, years, cost):
    expected_yearly = (value1 * prob1) + (value2 * prob2)
    total_income = expected_yearly * years
    result = total_income - cost
    
    v1_str = f"({value1})" if value1 < 0 else f"{value1}"
    v2_str = f"({value2})" if value2 < 0 else f"{value2}"
    
    step_str = f"(({v1_str} * {prob1}) + ({v2_str} * {prob2})) * {years} - {cost} = {expected_yearly:.2f} * {years} - {cost} = {total_income:.2f} - {cost} = {result:.2f}"
    return result, step_str

def generate_mermaid_tree(M1, D1, P1, D2, P2, M2, D1_b, P1_b, D2_b, P2_b, P3, P4, P1_c, P2_c,
                          exp_a, exp_b, exp_v_positive, exp_v, best_option):
    
    exp_a_pos, _ = calculate_expected_value(D1, P1_c, D2, P2_c, 4, M1)
    exp_b_pos, _ = calculate_expected_value(D1_b, P1_c, D2_b, P2_c, 4, M2)
    best_v_action = "Великий завод" if exp_a_pos >= exp_b_pos else "Малий завод"
    
    mermaid_code = f"""
graph LR
    Root["Рішення (ОПР)"] --> A(("А: Великий завод (М1={M1})<br>Очікуваний дохід: {exp_a}"))
    Root --> B(("Б: Малий завод (М2={M2})<br>Очікуваний дохід: {exp_b}"))
    Root --> V(("В: Відкласти на 1 рік<br>Очікуваний дохід: {exp_v}"))

    A --> A_DemHigh>"Великий попит (D1={D1}) P={P1}"]
    A --> A_DemLow>"Низький попит (D2={D2}) P={P2}"]

    B --> B_DemHigh>"Великий попит (D1_b={D1_b}) P={P1_b}"]
    B --> B_DemLow>"Низький попит (D2_b={D2_b}) P={P2_b}"]

    V --> V_PosInfo["Позитивна інформація<br>P={P3}<br>Очікуваний: {exp_v_positive}"]
    V --> V_NegInfo>"Негативна інформація<br>P={P4}<br>Будівництво не починається"]

    V_PosInfo --> V_BuildDecision(("Вибір: {best_v_action}"))
    
    V_BuildDecision -->|Якщо Великий завод| V_A_DemHigh>"Великий попит<br>(D1={D1}) P={P1_c}"]
    V_BuildDecision -->|Якщо Великий завод| V_A_DemLow>"Низький попит<br>(D2={D2}) P={P2_c}"]
    
    V_BuildDecision -->|Якщо Малий завод| V_B_DemHigh>"Великий попит<br>(D1_b={D1_b}) P={P1_c}"]
    V_BuildDecision -->|Якщо Малий завод| V_B_DemLow>"Низький попит<br>(D2_b={D2_b}) P={P2_c}"]

    %% Виділяємо найкраще рішення
    classDef bestNode fill:#d4edda,stroke:#28a745,stroke-width:2px;
    """
    
    if best_option == "A":
        mermaid_code += "class A bestNode;\n"
    elif best_option == "B":
        mermaid_code += "class B bestNode;\n"
    elif best_option == "V":
        mermaid_code += "class V bestNode;\n"
        
    return mermaid_code


def calculate_lab4(matrix):
    (M1, D1, P1, D2, P2, M2, D1_b, P1_b, D2_b, P2_b, P3, P4, P1_c, P2_c) = matrix
    
    steps = []
    
    exp_a, step_a = calculate_expected_value(D1, P1, D2, P2, 5, M1)
    steps.append({"title": "А: Побудувати великий завод", "calc": step_a})
    
    exp_b, step_b = calculate_expected_value(D1_b, P1_b, D2_b, P2_b, 5, M2)
    steps.append({"title": "Б: Побудувати маленький завод", "calc": step_b})
    
    exp_a_positive, step_a_pos = calculate_expected_value(D1, P1_c, D2, P2_c, 4, M1)
    exp_b_positive, step_b_pos = calculate_expected_value(D1_b, P1_c, D2_b, P2_c, 4, M2)
    
    steps.append({"title": "В: Позитивна інформація - Великий завод (4 роки)", "calc": step_a_pos})
    steps.append({"title": "В: Позитивна інформація - Малий завод (4 роки)", "calc": step_b_pos})
    
    exp_v_positive = max(exp_a_positive, exp_b_positive)
    best_v_choice = "Великий завод" if exp_a_positive >= exp_b_positive else "Малий завод"
    
    steps.append({"title": f"В: Вибір при позитивній інформації ({best_v_choice})", "calc": f"max({exp_a_positive:.2f}, {exp_b_positive:.2f}) = {exp_v_positive:.2f}"})
    
    exp_v_negative = 0
    exp_v = exp_v_positive * P3 + exp_v_negative * P4
    
    steps.append({"title": "В: Загальний очікуваний дохід для варіанту В", "calc": f"({exp_v_positive:.2f} * {P3}) + ({exp_v_negative} * {P4}) = {exp_v:.2f}"})
    
    exp_a = round(exp_a, 2)
    exp_b = round(exp_b, 2)
    exp_v = round(exp_v, 2)
    
    options = {
        "A": {"value": exp_a, "name": "Побудувати великий завод"},
        "B": {"value": exp_b, "name": "Побудувати маленький завод"},
        "V": {"value": exp_v, "name": "Відкласти будівництво на 1 рік"}
    }
    
    best_option_key = max(options, key=lambda k: options[k]["value"])
    
    mermaid_code = generate_mermaid_tree(
        M1, D1, P1, D2, P2, M2, D1_b, P1_b, D2_b, P2_b, P3, P4, P1_c, P2_c,
        exp_a, exp_b, round(exp_v_positive, 2), exp_v, best_option_key
    )

    return {
        "exp_a": exp_a,
        "exp_b": exp_b,
        "exp_v": exp_v,
        "steps": steps,
        "best_option_name": options[best_option_key]["name"],
        "mermaid_code": mermaid_code,
        "input_data": {
            "M1": M1, "D1": D1, "P1": P1, "D2": D2, "P2": P2,
            "M2": M2, "D1_b": D1_b, "P1_b": P1_b, "D2_b": D2_b, "P2_b": P2_b,
            "P3": P3, "P4": P4, "P1_c": P1_c, "P2_c": P2_c
        }
    }


def generate_statistics_chart(results_list):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import io
    import base64

    decision_counts = {
        "А: Побудувати великий завод": 0,
        "Б: Побудувати маленький завод": 0,
        "В: Відкласти будівництво на 1 рік": 0
    }
    
    name_mapping = {
        "Побудувати великий завод": "А: Побудувати великий завод",
        "Побудувати маленький завод": "Б: Побудувати маленький завод",
        "Відкласти будівництво на 1 рік": "В: Відкласти будівництво на 1 рік"
    }

    for res in results_list:
        best = res["best_option_name"]
        if best in name_mapping:
            decision_counts[name_mapping[best]] += 1

    labels = list(decision_counts.keys())
    values = list(decision_counts.values())

    plt.figure(figsize=(10, 6))
    bars = plt.bar(labels, values, color=['#1e3c72', '#2a5298', '#638bce'])
    
    plt.title('Статистика вибору оптимальної стратегії (Lab 4, {} варіантів)'.format(len(results_list)), pad=20)
    plt.xlabel('Оптимальна стратегія')
    plt.ylabel('Кількість варіантів')
    
    max_val = max(values) if values else 1
    plt.yticks(range(0, max_val + 2, max_val // 5 or 1))

    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 0.1, int(yval), ha='center', va='bottom', fontweight='bold')

    plt.tight_layout()

    buf = io.BytesIO()
    plt.savefig(buf, format='png', dpi=100)
    plt.close()
    
    buf.seek(0)
    encoded = base64.b64encode(buf.read()).decode('utf-8')
    return f"data:image/png;base64,{encoded}"

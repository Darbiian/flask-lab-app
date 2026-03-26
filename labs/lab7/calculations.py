import numpy as np
from scipy.optimize import linprog

def find_saddle_point(matrix):
    mat = np.array(matrix)
    row_mins = np.min(mat, axis=1)
    col_maxs = np.max(mat, axis=0)
    
    alpha = np.max(row_mins)
    beta = np.min(col_maxs)
    
    saddle_point = None
    if alpha == beta:
        for i in range(mat.shape[0]):
            for j in range(mat.shape[1]):
                if mat[i, j] == alpha and row_mins[i] == alpha and col_maxs[j] == beta:
                    saddle_point = (i, j, alpha)
                    break
            if saddle_point:
                break
                
    return alpha, beta, saddle_point, row_mins.tolist(), col_maxs.tolist()

def simplify_matrix(matrix):
    mat = np.array(matrix, dtype=float)
    rows_remaining = list(range(mat.shape[0]))
    cols_remaining = list(range(mat.shape[1]))
    
    steps = []
    
    changed = True
    while changed:
        changed = False
        
        i = 0
        while i < len(rows_remaining):
            j = 0
            while j < len(rows_remaining):
                if i != j:
                    row_i = mat[i]
                    row_j = mat[j]
                    if np.all(row_i >= row_j):
                        steps.append(f"Рядок {rows_remaining[i]+1} домінує над рядком {rows_remaining[j]+1}. Видаляємо рядок {rows_remaining[j]+1}.")
                        mat = np.delete(mat, j, axis=0)
                        rows_remaining.pop(j)
                        changed = True
                        break
                j += 1
            if changed:
                break
            i += 1
                
        if changed:
            continue
            
        i = 0
        while i < len(cols_remaining):
            j = 0
            while j < len(cols_remaining):
                if i != j:
                    col_i = mat[:, i]
                    col_j = mat[:, j]
                    if np.all(col_i <= col_j):
                        steps.append(f"Стовпець {cols_remaining[i]+1} домінує над стовпцем {cols_remaining[j]+1}. Видаляємо стовпець {cols_remaining[j]+1}.")
                        mat = np.delete(mat, j, axis=1)
                        cols_remaining.pop(j)
                        changed = True
                        break
                j += 1
            if changed:
                break
            i += 1
                
    if not steps:
        steps.append("Спрощення матриці неможливе (немає абсолютно домінуючих рядків або стовпців).")
        
    return mat.tolist(), rows_remaining, cols_remaining, steps

def solve_mixed_strategies(simp_matrix):
    mat = np.array(simp_matrix)
    m, n = mat.shape
    
    c1 = np.ones(m)
    A1_ub = -mat.T
    b1_ub = -np.ones(n)
    
    res1 = linprog(c1, A_ub=A1_ub, b_ub=b1_ub, bounds=(0, None), method='highs')
    
    c2 = -np.ones(n)
    A2_ub = mat
    b2_ub = np.ones(m)
    
    res2 = linprog(c2, A_ub=A2_ub, b_ub=b2_ub, bounds=(0, None), method='highs')
    
    if res1.success and res2.success:
        v = 1 / res1.fun
        p = res1.x * v
        q = res2.x * v
        return p.tolist(), q.tolist(), v
    else:
        return None, None, None

def format_strategy(strategy, total_len, remaining_indices):
    full_strategy = [0.0] * total_len
    for i, p_val in enumerate(strategy):
        full_strategy[remaining_indices[i]] = p_val
    return full_strategy

def calculate_lab7(matrix):
    steps = []
    
    alpha, beta, saddle_point, row_mins, col_maxs = find_saddle_point(matrix)
    steps.append(f"Мінімуми по рядках (α_i): {row_mins}")
    steps.append(f"Максимуми по стовпцях (β_j): {col_maxs}")
    steps.append(f"Нижня ціна гри α = {alpha}, Верхня ціна гри β = {beta}")
    
    if saddle_point:
        r, c, val = saddle_point
        steps.append(f"Знайдено сідлову точку: рядок {r+1}, стовпець {c+1}. Ціна гри V = {val}.")
        
        m_rows = len(matrix)
        n_cols = len(matrix[0])
        p = [1.0 if i == r else 0.0 for i in range(m_rows)]
        q = [1.0 if j == c else 0.0 for j in range(n_cols)]
        
        return {
            "saddle_point": True,
            "v": val,
            "p": p,
            "q": q,
            "steps": steps,
            "simp_matrix": matrix,   
            "matrix": matrix
        }
        
    steps.append("α ≠ β. Сідлової точки немає. Переходимо до змішаних стратегій.")
    
    simp_mat, rows_rem, cols_rem, simp_steps = simplify_matrix(matrix)
    steps.extend(simp_steps)
    
    steps.append(f"Розмірність спрощеної матриці: {len(rows_rem)}x{len(cols_rem)}.")
    
    p_opt, q_opt, v_opt = solve_mixed_strategies(simp_mat)
    
    if p_opt and q_opt:
        steps.append(f"Знайдено оптимальні змішані стратегії методами лінійного програмування.")
        
        full_p = format_strategy(p_opt, len(matrix), rows_rem)
        full_q = format_strategy(q_opt, len(matrix[0]), cols_rem)
        
        p_str = ", ".join([f"{val:.3f}" for val in full_p])
        q_str = ", ".join([f"{val:.3f}" for val in full_q])
        
        steps.append(f"P* = ({p_str})")
        steps.append(f"Q* = ({q_str})")
        steps.append(f"Ціна гри V = {v_opt:.3f}")
        
    else:
        full_p, full_q, v_opt = [], [], 0
        steps.append("Помилка при розв'язанні задачі лінійного програмування.")
        
    return {
        "saddle_point": False,
        "v": round(v_opt, 3) if v_opt else None,
        "p": [round(x, 3) for x in full_p] if full_p else [],
        "q": [round(x, 3) for x in full_q] if full_q else [],
        "steps": steps,
        "simp_matrix": simp_mat,
        "rows_rem": [r+1 for r in rows_rem],
        "cols_rem": [c+1 for c in cols_rem],
        "matrix": matrix
    }

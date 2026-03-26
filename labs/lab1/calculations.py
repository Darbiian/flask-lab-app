def is_reflexive(matrix):
    n = len(matrix)
    return all(matrix[i][i] == 1 for i in range(n))


def is_antireflexive(matrix):
    n = len(matrix)
    return all(matrix[i][i] == 0 for i in range(n))


def is_symmetric(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(n):
            if matrix[i][j] != matrix[j][i]:
                return False
    return True


def is_antisymmetric(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(n):
            if i != j and matrix[i][j] == 1 and matrix[j][i] == 1:
                return False
    return True


def is_asymmetric(matrix):
    n = len(matrix)

    for i in range(n):
        if matrix[i][i] != 0:
            return False

    for i in range(n):
        for j in range(n):
            if matrix[i][j] == 1 and matrix[j][i] == 1:
                return False

    return True


def is_transitive(matrix):
    n = len(matrix)
    for i in range(n):
        for j in range(n):
            if matrix[i][j] == 1:
                for k in range(n):
                    if matrix[j][k] == 1 and matrix[i][k] != 1:
                        return False
    return True
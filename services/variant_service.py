from models import Variant
from db import db
import json

def get_all_variants(lab_number):
    variants = Variant.query.filter_by(lab_number=lab_number) \
        .order_by(Variant.variant_number.asc()) \
        .all()
    return [v.variant_number for v in variants]


def get_matrix(lab_number, variant_number):
    variant = Variant.query.filter_by(
        lab_number=lab_number,
        variant_number=variant_number
    ).first()

    if variant:
        return json.loads(variant.matrix)

    return None

def save_variant(lab_number, variant_number, matrix):
    existing = Variant.query.filter_by(
        lab_number=lab_number,
        variant_number=variant_number
    ).first()

    if existing:
        existing.matrix = json.dumps(matrix)
    else:
        new_variant = Variant(
            lab_number=lab_number,
            variant_number=variant_number,
            matrix=json.dumps(matrix)
        )
        db.session.add(new_variant)

    db.session.commit()

def parse_variants_file(file, lab_number, size):
    content = file.read().decode("utf-8")
    lines = [line.strip() for line in content.splitlines() if line.strip()]

    i = 0
    while i < len(lines):
        try:
            variant_number = int(lines[i])
        except ValueError:
            i += 1
            continue

        i += 1
        matrix = []

        for _ in range(size):
            if i >= len(lines):
                break

            row = list(map(int, lines[i].split()))

            if len(row) != size:
                raise ValueError(
                    f"Помилка у форматі матриці для варіанту {variant_number}"
                )

            matrix.append(row)
            i += 1

        if len(matrix) == size:
            save_variant(lab_number, variant_number, matrix)


def parse_variants_file_lab4(file, lab_number):
    content = file.read().decode("utf-8")
    lines = [line.strip() for line in content.splitlines() if line.strip()]

    i = 0
    while i < len(lines):
        variant_number = i + 1
        try:
            row = list(map(float, lines[i].split()))
        except ValueError:
            i += 1
            continue
            
        if len(row) != 14:
            raise ValueError(
                f"Помилка у форматі даних для варіанту {variant_number}: очікується 14 значень, отримано {len(row)}"
            )

        save_variant(lab_number, variant_number, row)
        i += 1


import re

def parse_variants_file_lab5(file, lab_number):
    content = file.read().decode("utf-8")
    lines = [line.strip() for line in content.splitlines() if line.strip()]

    i = 0
    while i < len(lines):
        match = re.match(r'^(\d+)\.$', lines[i])
        if not match:
            i += 1
            continue

        variant_number = int(match.group(1))
        i += 1

        votes = []
        rankings = []

        while i < len(lines) and lines[i].isdigit():
            votes.append(int(lines[i]))
            i += 1
            
        homoglyphs = {'A': 'А', 'B': 'В', 'C': 'С', 'E': 'Е', 'H': 'Н', 'I': 'І', 'K': 'К', 'M': 'М', 'O': 'О', 'P': 'Р', 'T': 'Т', 'X': 'Х'}
        while i < len(lines) and "->" in lines[i]:
            raw_ranking = lines[i]
            ranking_list = []
            for cand in raw_ranking.split('->'):
                cand = cand.strip()
                for eng, ukr in homoglyphs.items():
                    cand = cand.replace(eng, ukr)
                ranking_list.append(cand)
                
            rankings.append(ranking_list)
            i += 1
            
        variant_data = []
        for v_count, rank in zip(votes, rankings):
            variant_data.append({
                "votes": v_count,
                "ranking": rank
            })

        if variant_data:
            save_variant(lab_number, variant_number, variant_data)

def parse_variants_file_lab7(file, lab_number):
    content = file.read().decode("utf-8")
    lines = [line.strip() for line in content.splitlines() if line.strip()]

    i = 0
    while i < len(lines):
        match = re.match(r'^(\d+)\.$', lines[i])
        if not match:
            i += 1
            continue
            
        variant_number = int(match.group(1))
        i += 1
        
        matrix = []
        for _ in range(5):
            if i < len(lines):
                try:
                    row = list(map(float, lines[i].split()))
                    if len(row) == 5:
                        matrix.append(row)
                except ValueError:
                    pass
                i += 1
                
        if len(matrix) == 5:
            save_variant(lab_number, variant_number, matrix)

def parse_variants_file_lab6(file, lab_number):
    content = file.read().decode("utf-8")
    lines = [line.strip() for line in content.splitlines() if line.strip()]

    i = 0
    while i < len(lines):
        match = re.match(r'^(\d+)\.$', lines[i])
        if not match:
            i += 1
            continue
            
        variant_number = int(match.group(1))
        i += 1
        
        goal = ""
        objects = []
        parameters = []
        experts = []
        
        while i < len(lines) and not re.match(r'^(\d+)\.$', lines[i]):
            line = lines[i]
            if line.startswith("Goal:"):
                goal = line.replace("Goal:", "").strip()
                i += 1
            elif line.startswith("Objects:"):
                obj_line = line.replace("Objects:", "").strip()
                objects = [o.strip() for o in obj_line.split(',')]
                i += 1
            elif line.startswith("Parameters:"):
                param_line = line.replace("Parameters:", "").strip()
                parameters = [p.strip() for p in param_line.split(',')]
                i += 1
            elif line.startswith("Expert") and "Weights:" in line:
                weight_str = line.split("Weights:")[1].strip()
                weights = list(map(float, weight_str.split()))
                
                i += 1
                if i < len(lines) and "Scores:" in lines[i]:
                    i += 1
                    matrix = []
                    for _ in range(len(objects)):
                        if i < len(lines) and lines[i].strip():
                            row = list(map(float, lines[i].split()))
                            matrix.append(row)
                            i += 1
                    experts.append({
                        "weights": weights,
                        "matrix": matrix
                    })
                    continue
            else:
                i += 1
            
        data = {
            "goal": goal,
            "objects": objects,
            "parameters": parameters,
            "experts": experts
        }
        
        save_variant(lab_number, variant_number, data)
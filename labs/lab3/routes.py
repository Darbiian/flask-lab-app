from flask import Blueprint, render_template, request, redirect, url_for
from services.variant_service import (
    get_all_variants,
    get_matrix,
    parse_variants_file,
)
from .calculations import calculate_all

lab3_bp = Blueprint(
    "lab3",
    __name__,
    template_folder="templates",
)

LAB_NUMBER = 3


@lab3_bp.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")

    if file:
        parse_variants_file(file, LAB_NUMBER, size=3)

    return redirect(url_for("lab3.index"))


@lab3_bp.route("/lab3", methods=["GET", "POST"])
def index():
    variants = get_all_variants(LAB_NUMBER)

    selected_variant = None
    matrix = None
    result = None
    
    p1, p2, p3 = 0.5, 0.3, 0.2
    alpha = 0.5

    if request.method == "POST":
        selected_variant = int(request.form.get("variant"))
        matrix = get_matrix(LAB_NUMBER, selected_variant)
        
        p1 = float(request.form.get("p1", 0.5))
        p2 = float(request.form.get("p2", 0.3))
        p3 = float(request.form.get("p3", 0.2))
        alpha = float(request.form.get("alpha", 0.5))

        if matrix:
            result = calculate_all(matrix, probabilities=[p1, p2, p3], alpha=alpha)

    return render_template(
        "lab3.html",
        variants=variants,
        selected_variant=selected_variant,
        matrix=matrix,
        result=result,
        p1=p1,
        p2=p2,
        p3=p3,
        alpha=alpha
    )

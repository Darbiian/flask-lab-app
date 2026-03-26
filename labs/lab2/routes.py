from flask import Blueprint, render_template, request
from .calculations import run_all_criteria
from services.variant_service import (
    parse_variants_file,
    get_matrix,
    get_all_variants,
)

lab2_bp = Blueprint("lab2", __name__, url_prefix="/lab2")

LAB_NUMBER = 2

@lab2_bp.route("/", methods=["GET", "POST"])
def lab2():
    variants = get_all_variants(LAB_NUMBER)
    matrix = None
    results = None
    alpha = 0.5
    selected_variant = None

    if request.method == "POST":
        action = request.form.get("action")

        if action == "upload" and "file" in request.files:
            file = request.files["file"]
            if file.filename != "":
                parse_variants_file(file, LAB_NUMBER, size=3)
                variants = get_all_variants(LAB_NUMBER)

        elif action == "calculate" and request.form.get("variant"):
            selected_variant = int(request.form["variant"])
            matrix = get_matrix(LAB_NUMBER, selected_variant)
            alpha = float(request.form.get("alpha", 0.5))
            if matrix:
                results = run_all_criteria(matrix, alpha)

    return render_template(
        "lab2.html",
        variants=variants,
        selected_variant=selected_variant,
        matrix=matrix,
        results=results,
        alpha=alpha
    )

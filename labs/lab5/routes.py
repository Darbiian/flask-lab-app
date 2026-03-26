from flask import Blueprint, render_template, request, redirect, url_for
from services.variant_service import (
    get_all_variants,
    get_matrix,
    parse_variants_file_lab5,
)
from .calculations import calculate_lab5

lab5_bp = Blueprint(
    "lab5",
    __name__,
    template_folder="templates",
)

LAB_NUMBER = 5


@lab5_bp.route("/lab5/upload", methods=["POST"])
def upload():
    file = request.files.get("file")

    if file:
        parse_variants_file_lab5(file, LAB_NUMBER)

    return redirect(url_for("lab5.index"))


@lab5_bp.route("/lab5", methods=["GET", "POST"])
def index():
    variants = get_all_variants(LAB_NUMBER)

    selected_variant = None
    matrix = None
    result = None

    if request.method == "POST":
        selected_variant = int(request.form.get("variant"))
        matrix = get_matrix(LAB_NUMBER, selected_variant)

        if matrix:
            result = calculate_lab5(matrix)

    return render_template(
        "lab5.html",
        variants=variants,
        selected_variant=selected_variant,
        matrix=matrix,
        result=result
    )

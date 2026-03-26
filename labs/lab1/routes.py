from flask import Blueprint, render_template, request
from .calculations import (
    is_reflexive,
    is_antireflexive,
    is_symmetric,
    is_asymmetric,
    is_antisymmetric,
    is_transitive,
)
from services.variant_service import (
    parse_variants_file,
    get_matrix,
    get_all_variants,
)

lab1_bp = Blueprint("lab1", __name__, url_prefix="/lab1")

LAB_NUMBER = 1


@lab1_bp.route("/", methods=["GET", "POST"])
def lab1():

    if request.method == "POST":

        if "file" in request.files:
            file = request.files["file"]
            if file.filename != "":
                parse_variants_file(file, LAB_NUMBER, size=5)

        if "variant" in request.form and request.form["variant"] != "":
            variant_number = int(request.form["variant"])
            matrix = get_matrix(LAB_NUMBER, variant_number)

            if matrix:

                results = {
                    "Рефлексивність": is_reflexive(matrix),
                    "Антирефлексивність": is_antireflexive(matrix),
                    "Симетричність": is_symmetric(matrix),
                    "Антисиметричність": is_antisymmetric(matrix),
                    "Асиметричність": is_asymmetric(matrix),
                    "Транзитивність": is_transitive(matrix),
                }

                return render_template(
                    "lab1.html",
                    variants=get_all_variants(LAB_NUMBER),
                    selected_variant=variant_number,
                    matrix=matrix,
                    results=results
                )

    return render_template(
        "lab1.html",
        variants=get_all_variants(LAB_NUMBER)
    )

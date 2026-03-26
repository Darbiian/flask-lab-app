from flask import Blueprint, render_template, request, redirect, url_for
from services.variant_service import (
    get_all_variants,
    get_matrix,
    parse_variants_file_lab6,
)
from .calculations import calculate_lab6

lab6_bp = Blueprint(
    "lab6",
    __name__,
    template_folder="templates",
)

LAB_NUMBER = 6

@lab6_bp.route("/lab6/upload", methods=["POST"])
def upload():
    file = request.files.get("file")

    if file:
        parse_variants_file_lab6(file, LAB_NUMBER)

    return redirect(url_for("lab6.index"))

@lab6_bp.route("/lab6", methods=["GET", "POST"])
def index():
    variants = get_all_variants(LAB_NUMBER)

    selected_variant = None
    data = None
    result = None

    if request.method == "POST":
        selected_variant = int(request.form.get("variant"))
        data = get_matrix(LAB_NUMBER, selected_variant)

        if data:
            result = calculate_lab6(data)

    return render_template(
        "lab6.html",
        variants=variants,
        selected_variant=selected_variant,
        data=data,
        result=result
    )

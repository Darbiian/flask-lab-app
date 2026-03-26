from flask import Blueprint, render_template, request, redirect, url_for
from services.variant_service import (
    get_all_variants,
    get_matrix,
    parse_variants_file_lab4,
)
from .calculations import calculate_lab4

lab4_bp = Blueprint(
    "lab4",
    __name__,
    template_folder="templates",
)

LAB_NUMBER = 4


@lab4_bp.route("/lab4/upload", methods=["POST"])
def upload():
    file = request.files.get("file")

    if file:
        parse_variants_file_lab4(file, LAB_NUMBER)

    return redirect(url_for("lab4.index"))


@lab4_bp.route("/lab4", methods=["GET", "POST"])
def index():
    variants = get_all_variants(LAB_NUMBER)

    selected_variant = None
    matrix = None
    result = None

    if request.method == "POST":
        selected_variant = int(request.form.get("variant"))
        matrix = get_matrix(LAB_NUMBER, selected_variant)

        if matrix:
            result = calculate_lab4(matrix)

    return render_template(
        "lab4.html",
        variants=variants,
        selected_variant=selected_variant,
        matrix=matrix,
        result=result
    )

@lab4_bp.route("/lab4/statistics", methods=["GET"])
def statistics():
    variants_list = get_all_variants(LAB_NUMBER)
    all_results = []
    
    from .calculations import calculate_lab4, generate_statistics_chart

    for v in variants_list:
        matrix = get_matrix(LAB_NUMBER, v)
        if matrix:
            res = calculate_lab4(matrix)
            # Add variant number back to the dict for template rendering
            res["variant_number"] = v
            all_results.append(res)
            
    chart_base64 = None
    if all_results:
        chart_base64 = generate_statistics_chart(all_results)
        
    return render_template(
        "lab4_statistics.html",
        results=all_results,
        chart_base64=chart_base64
    )

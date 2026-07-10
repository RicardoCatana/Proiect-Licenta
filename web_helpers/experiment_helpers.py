from config.library_catalog import LIBRARY_CATALOG, LIBRARY_ORDER
from database.select import get_experiments
from database.connection import get_connection
from flask import render_template, request


def build_experiment_context(connection, request_values):
    experiments = get_experiments(connection) #citim toate experimentele
    if not experiments:
        return {
            "experiments": [],
            "current_experiment": None,
            "current_experiment_id": None,
        }
    # luam din request experimentul selectat de utilizator
    requested_id = request_values.get("experiment_id", type=int)
    current_experiment = next(
        (experiment for experiment in experiments if experiment["id"] == requested_id),
        None,
    ) or experiments[0] #daca nu il gasim, folosim primul experiment

    return {
        "experiments": experiments,
        "current_experiment": current_experiment,
        "current_experiment_id": current_experiment["id"],
    }


def build_home_context(request_args):
    return {
        "selected_input_file_size": request_args.get("input_file_size", "all"),
        "selected_repeats": request_args.get("repeats", 5, type=int),
        "success": request_args.get("success"),
    }


def build_library_context(request_args):
    selected_library_key = request_args.get("library", LIBRARY_ORDER[0])

    if selected_library_key not in LIBRARY_CATALOG:
        selected_library_key = LIBRARY_ORDER[0]

    return { # Construim lista de biblioteci disp. pentru dropdown
        "library_options": [
            {
                "key": key,
                "display_name": LIBRARY_CATALOG[key]["display_name"],
            }
            for key in LIBRARY_ORDER
        ],
        "selected_library_key": selected_library_key,
        "selected_library": LIBRARY_CATALOG[selected_library_key],
    }


def render_page(template_name, page_title, active_page, extra_context=None):
    connection = get_connection()
    try:
        experiment_ctx = build_experiment_context(connection, request.values)
        # Randarea paginii HTML; se trimit parametrii catre template
        return render_template(
            template_name,
            page_title=page_title,
            active_page=active_page,
            **experiment_ctx,
            **(extra_context or {}),
        )
    finally:
        connection.close()


def render_results_page(template_name, page_title, active_page, context_builder, fetch_fn):
    connection = get_connection()
    try: #construim contextul specific paginii de rezultate
        page_ctx = context_builder(
            connection=connection,
            fetch_fn=fetch_fn,
            request_values=request.values, #pt experiment id
            request_args=request.args, # doar param. GET din url
        )

        return render_template(
            template_name,
            page_title=page_title,
            active_page=active_page,
            **page_ctx,
        )
    finally:
        connection.close()
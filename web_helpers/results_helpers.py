from collections import defaultdict
from web_helpers.experiment_helpers import build_experiment_context

RESULT_FILTER_KEYS = ("library", "algorithm", "operation", "input_file_size")

SECTION_ORDER = [
    ("symmetric", "encrypt"),
    ("symmetric", "decrypt"),
    ("asymmetric", "encrypt"),
    ("asymmetric", "decrypt"),
    ("hash", "hash"),
]

CATEGORY_LABELS = {
    "symmetric": "Criptare simetrică",
    "asymmetric": "Criptare asimetrică",
    "hash": "Hashing",
}

OPERATION_LABELS = {
    "encrypt": "Criptare",
    "decrypt": "Decriptare",
    "hash": "Hash",
}

PLACE_KEYS = ["first_places", "second_places", "third_places", "fourth_places"]

def build_result_filters(request_args):
    return {
        key: request_args.get(key, "").strip()
        for key in RESULT_FILTER_KEYS
    }

# Construieste optiunile care apar in dropdown urile de filtrare
def build_result_filter_options(results):
    return {
        "libraries": sorted({row["library"] for row in results}),
        "algorithms": sorted({row["algorithm"] for row in results}),
        "operations": sorted({row["operation"] for row in results}),
        "input_file_sizes": sorted({row["input_file_size"] for row in results}),
    }

#  Aplica filtrele selectate asupra listei de rezultate
def apply_result_filters(results, selected_filters):
    filtered_results = []

    for row in results:
        keep_row = True

        for key in RESULT_FILTER_KEYS:
            if selected_filters[key] and str(row[key]) != selected_filters[key]:
                keep_row = False
                break

        if keep_row:
            filtered_results.append(row)

    return filtered_results

# Obtinem conextul experimentului selectat si rezultatele asociate
def get_page_results(connection, fetch_fn, request_values):
    experiment_ctx = build_experiment_context(connection, request_values)

    if experiment_ctx["current_experiment"]:
        results = fetch_fn(connection, experiment_ctx["current_experiment_id"])
    else:
        results = []

    return experiment_ctx, results


def get_section_title(category, operation):
    return f"{CATEGORY_LABELS[category]} – {OPERATION_LABELS[operation]}"


def build_results_page_context(connection, fetch_fn, request_values, request_args):
    experiment_ctx, results = get_page_results(connection, fetch_fn, request_values)

    selected_filters = build_result_filters(request_args)
    filter_options = build_result_filter_options(results)
    filtered_results = apply_result_filters(results, selected_filters)

    return {
        "results": filtered_results,
        "filter_options": filter_options,
        "selected_filters": selected_filters,
        "has_active_filters": any(selected_filters.values()),
        **experiment_ctx,
    }


def build_ranking_sections(results):
    """
    Construieste sectiunile de ranking pe categorii, operatii si dimensiuni de bloc
    Pentru fiecare grup, sunt sortate dupa timpul mediu de executie
    """
    grouped = defaultdict(lambda: defaultdict(list))

    for row in results:
        grouped[(row["category"], row["operation"])][row["input_file_size"]].append(row)

    sections = []

    for category, operation in SECTION_ORDER: # pentru sectiuni, obtinem grupurile categorie+operatie
        file_groups = grouped.get((category, operation))
        if not file_groups:
            continue

        rows = []

        for input_file_size, file_results in sorted(file_groups.items()):
            rows.append({ #construim randurile sectiunii
                "input_file_size": input_file_size,
                "ranked_libraries": sorted(file_results, key=lambda r: r["mean_time_ms"]),
            })

        sections.append({
            "title": get_section_title(category, operation),
            "rows": rows,
        })

    return sections

# Construieste clasamentul general al librariilor in functie de pozitiile lor
# Numara de cate ori obtine fiecare locul 1/2/3/4
def build_general_ranking(sections):
    ranking = {}

    for section in sections:
        for row in section["rows"]:
            ranked_libraries = row["ranked_libraries"][:4]

            for index, result in enumerate(ranked_libraries):
                lib = result["library"]

                if lib not in ranking:
                    ranking[lib] = {
                        "library": lib,
                        "first_places": 0,
                        "second_places": 0,
                        "third_places": 0,
                        "fourth_places": 0,
                    }

                ranking[lib][PLACE_KEYS[index]] += 1

    return sorted(
        ranking.values(),
        key=lambda r: (
            -r["first_places"],
            -r["second_places"],
            -r["third_places"],
            -r["fourth_places"],
            r["library"].lower(),
        ),
    )


def build_ranking_page_context(connection, fetch_fn, request_values, request_args):
    experiment_ctx, results = get_page_results(connection, fetch_fn, request_values)

    ranking_sections = build_ranking_sections(results)
    general_ranking = build_general_ranking(ranking_sections)

    return {
        "ranking_sections": ranking_sections,
        "general_ranking": general_ranking,
        **experiment_ctx,
    }


CHART_METRICS = {
    "time": ("mean_time_ms", "ms"),
    "memory": ("mean_memory_kb", "MiB"),
    "throughput": ("mean_throughput_mb_s", "MB/s"),
}


def build_charts_page_context(connection, fetch_fn, request_values, request_args):
    experiment_ctx, results = get_page_results(connection, fetch_fn, request_values)

    input_file_size_options = sorted({row["input_file_size"] for row in results})
    selected_input_file_size = request_args.get(
        "input_file_size",
        str(max(input_file_size_options)) if input_file_size_options else ""
    ).strip()

    selected_metric = request_args.get("metric", "time").strip()
    metric_key, metric_unit = CHART_METRICS[selected_metric]

    filtered_results = []

    for row in results:
        if str(row["input_file_size"]) == selected_input_file_size:
            filtered_results.append(row)

    chart_sections = []

    for category, operation in SECTION_ORDER:
        section_rows = []

        for row in filtered_results:
            if row["category"] == category and row["operation"] == operation:
                if row.get(metric_key) is not None:
                    section_rows.append(row)

        if not section_rows:
            continue

        if selected_metric == "throughput":
            section_rows.sort(key=lambda row: row[metric_key], reverse=True)
        else:
            section_rows.sort(key=lambda row: row[metric_key])

        max_value = max(row[metric_key] for row in section_rows)

        if max_value <= 0:
            max_value = 1

        rows_for_template = []

        for row in section_rows:
            value = row[metric_key]

            if selected_metric == "memory":
                value = value / 1024

            rows_for_template.append({
                "library": row["library"],
                "algorithm": row["algorithm"],
                "value_display": f"{value:.2f}",
                "bar_percent": round((row[metric_key] / max_value) * 100, 2),
            })

        chart_sections.append({
            "title": get_section_title(category, operation),
            "unit": metric_unit,
            "rows": rows_for_template,
        })

    return {
        "selected_input_file_size": selected_input_file_size,
        "input_file_size_options": input_file_size_options,
        "selected_metric": selected_metric,
        "chart_sections": chart_sections,
        **experiment_ctx,
    }
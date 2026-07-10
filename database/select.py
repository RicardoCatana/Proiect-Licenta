import json


EXPERIMENTS_QUERY = """
    SELECT id, input_selection, repeats,
           environment_json, created_at
    FROM experiments
    ORDER BY created_at DESC, id DESC
"""

AVERAGE_RESULTS_QUERY = """
    SELECT library, category, algorithm, operation,
        input_file_name,
        input_file_size_bytes AS input_file_size,
        ROUND(AVG(time_ms), 4) AS mean_time_ms,
        ROUND(AVG(memory_kb), 4) AS mean_memory_kb,
        ROUND(AVG(throughput_mb_s), 4) AS mean_throughput_mb_s,
        COUNT(*) AS runs
    FROM benchmark_runs
    WHERE experiment_id = %s
    GROUP BY library, category, algorithm, operation, input_file_name, input_file_size_bytes
    ORDER BY category, input_file_size_bytes, library, algorithm, operation
"""

STABILITY_RESULTS_QUERY = """
    WITH ranked_time AS (
        SELECT library, category, algorithm, operation,
            input_file_name,
            input_file_size_bytes, time_ms,
            ROW_NUMBER() OVER (
                PARTITION BY library, category, algorithm, operation, input_file_name, input_file_size_bytes
                ORDER BY time_ms
            ) AS time_position,
            COUNT(*) OVER (
                PARTITION BY library, category, algorithm, operation, input_file_name, input_file_size_bytes
            ) AS runs
        FROM benchmark_runs
        WHERE experiment_id = %s
    )

    SELECT library, category, algorithm, operation,
        input_file_name,
        input_file_size_bytes AS input_file_size,
        ROUND(AVG(
            CASE
                WHEN time_position IN (
                    FLOOR((runs + 1) / 2),
                    FLOOR((runs + 2) / 2)
                )
                THEN time_ms
            END
        ), 4) AS median_time_ms,
        ROUND(STDDEV_SAMP(time_ms), 4) AS stddev_time_ms,
        ROUND(MIN(time_ms), 4) AS min_time_ms,
        ROUND(MAX(time_ms), 4) AS max_time_ms,
        ROUND((STDDEV_SAMP(time_ms) / NULLIF(AVG(time_ms), 0)) * 100, 4) AS cv_time_percent,
        MAX(runs) AS runs
    FROM ranked_time
    GROUP BY library, category, algorithm, operation, input_file_name, input_file_size_bytes
    ORDER BY category, algorithm, input_file_size_bytes, library, operation
"""


def _fetch_all(connection, query, values=None):
    cursor = connection.cursor(dictionary=True)
    try:
        if values is None:
            cursor.execute(query)
        else:
            cursor.execute(query, values)

        return cursor.fetchall()
    finally:
        cursor.close()


def _fetch_for_experiment(connection, query, experiment_id):
    return _fetch_all(connection, query, (experiment_id,))


def _parse_environment_json(raw_value):
    if not raw_value:
        return None

    try:
        return json.loads(raw_value)
    except json.JSONDecodeError:
        return None


def get_experiments(connection):
    experiments = _fetch_all(connection, EXPERIMENTS_QUERY)

    for experiment in experiments:
        experiment["environment"] = _parse_environment_json(experiment["environment_json"])

    return experiments


def get_average_results(connection, experiment_id):
    return _fetch_for_experiment(connection, AVERAGE_RESULTS_QUERY, experiment_id)


def get_stability_results(connection, experiment_id):
    return _fetch_for_experiment(connection, STABILITY_RESULTS_QUERY, experiment_id)
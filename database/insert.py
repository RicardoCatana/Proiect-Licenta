def create_experiment(connection, input_selection, repeats, environment_json=None):
    cursor = connection.cursor()
    try:
        cursor.execute(
            """INSERT INTO experiments (input_selection, repeats, environment_json)
               VALUES (%s, %s, %s)""",
            (input_selection, repeats, environment_json),
        )
        connection.commit()
        return cursor.lastrowid
    finally:
        cursor.close()


def insert_benchmark(connection, experiment_id, library, algorithm, operation, category,
                     input_file_name, input_file_size_bytes, run_index, time_ms, memory_kb,
                     throughput_mb_s=None):
    if experiment_id is None:
        return

    cursor = connection.cursor()
    try:
        cursor.execute(
            """INSERT INTO benchmark_runs
               (experiment_id, library, algorithm, category,
                operation, input_file_name, input_file_size_bytes, run_index,
                time_ms, memory_kb, throughput_mb_s)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
            (experiment_id, library, algorithm, category,
             operation, input_file_name, input_file_size_bytes, run_index,
             time_ms, memory_kb, throughput_mb_s),
        )
        connection.commit()
    finally:
        cursor.close()
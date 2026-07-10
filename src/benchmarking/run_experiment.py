from pathlib import Path
from database.connection import get_connection
from database.insert import create_experiment
from src.benchmarks.asymmetric import run_asymmetric_benchmarks
from src.benchmarks.hashing import run_hash_benchmarks
from src.benchmarks.symmetric import run_symmetric_benchmarks
from config.environment import collect_environment_metadata

INPUT_FILE_MAP = {
    "all": [
        Path("data/input/fisier_1mb.txt"),
        Path("data/input/fisier_4mb.txt"),
        Path("data/input/fisier_16mb.txt"),
        Path("data/input/fisier_32mb.txt"),
        Path("data/input/fisier_64mb.txt"),
        Path("data/input/fisier_128mb.txt"),
    ],
    "1mb": [Path("data/input/fisier_1mb.txt")],
    "4mb": [Path("data/input/fisier_4mb.txt")],
    "16mb": [Path("data/input/fisier_16mb.txt")],
    "32mb": [Path("data/input/fisier_32mb.txt")],
    "64mb": [Path("data/input/fisier_64mb.txt")],
    "128mb": [Path("data/input/fisier_128mb.txt")],
}

WARMUP_RUNS = 3


def run_selected_experiment(input_file_size_key, repeats):
    selected_key = input_file_size_key if input_file_size_key in INPUT_FILE_MAP else "all"
    input_files = INPUT_FILE_MAP[selected_key]

    connection = get_connection()
    try:
        environment_json = collect_environment_metadata(
            input_selection=selected_key,
            input_files=input_files,
            repeats=repeats,
            warmup_runs=WARMUP_RUNS)

        experiment_id = create_experiment(
            connection,
            input_selection=selected_key,
            repeats=repeats,
            environment_json=environment_json)

        for input_file in input_files:
            run_symmetric_benchmarks(connection, experiment_id, input_file=input_file,
                repeats=repeats, warmup_runs=WARMUP_RUNS)
            run_hash_benchmarks(connection, experiment_id, input_file=input_file,
                repeats=repeats, warmup_runs=WARMUP_RUNS)

        run_asymmetric_benchmarks(connection, experiment_id,
            repeats=repeats, warmup_runs=WARMUP_RUNS)

        return experiment_id
    finally:
        connection.close()
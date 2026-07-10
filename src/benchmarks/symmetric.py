from src.benchmarks.rotation import run_rotated
from src.benchmarking.library_runners import (run_cryptography_symmetric,
                                              run_pycryptodome_symmetric, run_pynacl_symmetric, run_openssl_symmetric)

RUNNERS = [run_pycryptodome_symmetric, run_cryptography_symmetric, run_pynacl_symmetric, run_openssl_symmetric]


def run_symmetric_benchmarks(connection, experiment_id, input_file, repeats=10, warmup_runs=0):
    input_label = f"{input_file.name} ({input_file.stat().st_size} bytes)"
    warmup_runners = [lambda runner=runner: runner(connection, None, input_file, 0) for runner in RUNNERS]
    benchmark_runners = [lambda run_index, runner=runner: runner(connection, experiment_id, input_file, run_index) for runner in RUNNERS]
    run_rotated(warmup_runners, benchmark_runners, repeats, warmup_runs, "Symmetric", input_label)
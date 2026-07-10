from src.benchmarks.rotation import run_rotated
from src.benchmarking.library_runners import (run_cryptography_asymmetric,
                                              run_pycryptodome_asymmetric, run_pynacl_asymmetric, run_openssl_asymmetric)


RUNNERS = [run_pycryptodome_asymmetric, run_cryptography_asymmetric, run_pynacl_asymmetric, run_openssl_asymmetric]


def run_asymmetric_benchmarks(connection, experiment_id, repeats=10, warmup_runs=0):
    warmup_runners = [lambda runner=runner: runner(connection, None, 0) for runner in RUNNERS]
    benchmark_runners = [lambda run_index, runner=runner: runner(connection, experiment_id, run_index) for runner in RUNNERS]
    run_rotated(warmup_runners, benchmark_runners, repeats, warmup_runs, "Asymmetric")

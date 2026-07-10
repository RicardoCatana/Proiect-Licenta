def get_rotated_runners(runners, rotation_index):
    if not runners:
        return []
    offset = rotation_index % len(runners)
    return runners[offset:] + runners[:offset]



def run_rotated(warmup_runners, benchmark_runners, repeats, warmup_runs, label, context_label=None):
    for i in range(warmup_runs):
        suffix = f" pentru {context_label}" if context_label is not None else ""
        print(f"[{label}] Warm-up {i + 1}/{warmup_runs}{suffix}")
        for runner in get_rotated_runners(warmup_runners, i):
            runner()

    for i in range(repeats):
        run_index = i + 1
        suffix = f" pentru {context_label}" if context_label is not None else ""
        print(f"[{label}] Rulare {run_index}/{repeats}{suffix}")
        for runner in get_rotated_runners(benchmark_runners, i):
            runner(run_index)
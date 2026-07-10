import filecmp
import threading
import time

import psutil

ASYMMETRIC_PAYLOAD_SIZE = 32
MEMORY_SAMPLE_INTERVAL = 0.001


def _get_process_tree_memory(process):
    total_memory = process.memory_info().rss #memoria din procesul principal

    for child in process.children(recursive=True):
        try: #adaugam memoria folosita de procesele copil
            total_memory += child.memory_info().rss
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            continue

    return total_memory


def _monitor_memory(process, stop_event, peak_memory):
    # Ruleaza in paralel cu operatiile cripto; urmarim varful memoriei
    while not stop_event.is_set():
        try:
            current_memory = _get_process_tree_memory(process)

            if current_memory > peak_memory[0]:
                peak_memory[0] = current_memory
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

        stop_event.wait(MEMORY_SAMPLE_INTERVAL)


def _start_memory_monitor():
    process = psutil.Process()
    baseline_memory = _get_process_tree_memory(process) #memoria initiala
    peak_memory = [baseline_memory]
    stop_event = threading.Event() #eveniment pt a anunta threadul cand sa se opreasca
    # Creeaza thread-ul care va monitoriza memoria in paralel
    monitor_thread = threading.Thread(
        target=_monitor_memory,
        args=(process, stop_event, peak_memory),
        daemon=True,
    )
    monitor_thread.start()

    return process, baseline_memory, peak_memory, stop_event, monitor_thread


def _stop_memory_monitor(process, baseline_memory, peak_memory,
                         stop_event, monitor_thread):
    try: # o ultima citire a memoriei inainte de oprirea monitorizarii
        current_memory = _get_process_tree_memory(process)

        if current_memory > peak_memory[0]:
            peak_memory[0] = current_memory
    except (psutil.NoSuchProcess, psutil.AccessDenied):
        pass

    stop_event.set() #semnalul de oprire
    monitor_thread.join() # asteapta sa se opreasca corect

    memory_difference = peak_memory[0] - baseline_memory
    return round(max(memory_difference, 0) / 1024, 2)


def run_file_benchmark(input_file, operation, output_file=None,
                       throughput_size_bytes=None):
    if output_file is not None:
        output_file.parent.mkdir(parents=True, exist_ok=True)

    process, baseline_memory, peak_memory, stop_event, monitor_thread = (
        _start_memory_monitor()
    )

    start_time = time.perf_counter()

    try:
        if output_file is None:
            operation(input_file) #doar input pt hash
        else:
            operation(input_file, output_file)
    finally:
        end_time = time.perf_counter()
        memory_kb = _stop_memory_monitor(
            process,
            baseline_memory,
            peak_memory,
            stop_event,
            monitor_thread,
        )

    if throughput_size_bytes is None:
        throughput_size_bytes = input_file.stat().st_size

    elapsed_seconds = end_time - start_time
    throughput = (
        (throughput_size_bytes / 1_000_000) / elapsed_seconds
        if elapsed_seconds else 0
    )

    return (
        round(elapsed_seconds * 1000, 4),
        memory_kb,
        round(throughput, 4),
    )


def run_single_benchmark(operation):
    process, baseline_memory, peak_memory, stop_event, monitor_thread = (
        _start_memory_monitor()
    )

    start_time = time.perf_counter()

    try:
        result = operation()
    finally:
        end_time = time.perf_counter()
        memory_kb = _stop_memory_monitor(
            process,
            baseline_memory,
            peak_memory,
            stop_event,
            monitor_thread,
        )

    return result, round((end_time - start_time) * 1000, 4), memory_kb


def files_are_equal(file1, file2):
    return filecmp.cmp(file1, file2, shallow=False)
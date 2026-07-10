from uuid import uuid4

from database.insert import insert_benchmark
from src.benchmarking.measurement import run_file_benchmark, run_single_benchmark, files_are_equal, ASYMMETRIC_PAYLOAD_SIZE


ASYMMETRIC_INPUT_FILE_NAME = "payload_32_bytes"


def _build_run_output_file(base_file, experiment_id, run_index):
    run_label = "warmup" if experiment_id is None else f"run{run_index}"
    unique_label = uuid4().hex[:8]
    return base_file.with_name(f"{base_file.stem}_{run_label}_{unique_label}{base_file.suffix}")


def _delete_temporary_file(file_path):
    try:
        file_path.unlink(missing_ok=True)
    except OSError:
        pass


def run_symmetric(connection, experiment_id, input_file, run_index,
                  library, algorithm, generate_key, encrypt_file, decrypt_file, enc_file, dec_file):
    key = generate_key()
    input_file_name = input_file.name
    input_file_size = input_file.stat().st_size

    current_enc_file = _build_run_output_file(enc_file, experiment_id, run_index)
    current_dec_file = _build_run_output_file(dec_file, experiment_id, run_index)

    try:
        enc_time, enc_mem, enc_tp = run_file_benchmark(
            input_file, lambda source, target, k=key: encrypt_file(k, source, target), current_enc_file, input_file_size)
        insert_benchmark(connection, experiment_id, library, algorithm,
                         "encrypt", "symmetric", input_file_name, input_file_size,
                         run_index, enc_time, enc_mem, enc_tp)

        dec_time, dec_mem, dec_tp = run_file_benchmark(
            current_enc_file, lambda source, target, k=key: decrypt_file(k, source, target), current_dec_file, input_file_size)
        insert_benchmark(connection, experiment_id, library, algorithm,
                         "decrypt", "symmetric", input_file_name, input_file_size,
                         run_index, dec_time, dec_mem, dec_tp)

        if not files_are_equal(input_file, current_dec_file):
            raise ValueError(f"Fișierul decriptat nu corespunde cu fișierul inițial pentru {library} {algorithm}.")
    finally:
        _delete_temporary_file(current_enc_file)
        _delete_temporary_file(current_dec_file)


def run_asymmetric(connection, experiment_id, run_index,
                   library, algorithm, generate_payload, generate_keys, encrypt, decrypt):
    private_key, public_key = generate_keys()
    payload = generate_payload()

    encrypted_payload, enc_time, enc_mem = run_single_benchmark(lambda: encrypt(public_key, payload))
    insert_benchmark(connection, experiment_id, library, algorithm,
                     "encrypt", "asymmetric", ASYMMETRIC_INPUT_FILE_NAME,
                     ASYMMETRIC_PAYLOAD_SIZE, run_index, enc_time, enc_mem)

    decrypted_payload, dec_time, dec_mem = run_single_benchmark(lambda: decrypt(private_key, encrypted_payload))
    if decrypted_payload != payload:
        raise ValueError(f"Cheia decriptată nu corespunde pentru {library} {algorithm}.")

    insert_benchmark(connection, experiment_id, library, algorithm,
                     "decrypt", "asymmetric", ASYMMETRIC_INPUT_FILE_NAME,
                     ASYMMETRIC_PAYLOAD_SIZE, run_index, dec_time, dec_mem)


def run_hash(connection, experiment_id, input_file, run_index, library, algorithm, hash_file):
    input_file_name = input_file.name
    input_file_size = input_file.stat().st_size

    hash_time, hash_mem, hash_tp = run_file_benchmark(input_file, hash_file, throughput_size_bytes=input_file_size)
    insert_benchmark(connection, experiment_id, library, algorithm,
                     "hash", "hash", input_file_name, input_file_size,
                     run_index, hash_time, hash_mem, hash_tp)
from pathlib import Path
from src.benchmarking.operations import run_symmetric, run_asymmetric, run_hash
from src.wrappers.cryptography_wrapper import (aes_generate_key as crypto_aes_gen_key,
    aes_encrypt_file as crypto_aes_enc_file, aes_decrypt_file as crypto_aes_dec_file, rsa_generate_keys as crypto_rsa_gen_keys,
    rsa_encrypt as crypto_rsa_enc, rsa_decrypt as crypto_rsa_dec, sha256_hash_file as crypto_sha256_file)
from src.wrappers.pycryptodome_wrapper import (aes_generate_key as pycr_aes_gen_key,
    aes_encrypt_file as pycr_aes_enc_file, aes_decrypt_file as pycr_aes_dec_file, rsa_generate_keys as pycr_rsa_gen_keys,
    rsa_encrypt as pycr_rsa_enc, rsa_decrypt as pycr_rsa_dec, sha256_hash_file as pycr_sha256_file)
from src.wrappers.openssl_wrapper import (aes_generate_key as openssl_aes_gen_key,
    aes_encrypt_file as openssl_aes_enc_file, aes_decrypt_file as openssl_aes_dec_file, rsa_generate_keys as openssl_rsa_gen_keys,
    rsa_encrypt as openssl_rsa_enc, rsa_decrypt as openssl_rsa_dec, sha256_hash_file as openssl_sha256_file)
from src.wrappers.pynacl_wrapper import (xchacha_generate_key, xchacha_encrypt_file, xchacha_decrypt_file,
    curve_generate_keys, curve_encrypt, curve_decrypt, blake2b_hash_file)

CRYPTOGRAPHY_ENC_FILE = Path("data/encrypted/cryptography/aes.enc")
CRYPTOGRAPHY_DEC_FILE = Path("data/encrypted/cryptography/aes.dec")

PYCRYPTODOME_ENC_FILE = Path("data/encrypted/pycryptodome/aes.enc")
PYCRYPTODOME_DEC_FILE = Path("data/encrypted/pycryptodome/aes.dec")

OPENSSL_ENC_FILE = Path("data/encrypted/openssl/aes.enc")
OPENSSL_DEC_FILE = Path("data/encrypted/openssl/aes.dec")

PYNACL_ENC_FILE = Path("data/encrypted/pynacl/xchacha.enc")
PYNACL_DEC_FILE = Path("data/encrypted/pynacl/xchacha.dec")


def run_cryptography_symmetric(connection, experiment_id, input_file, run_index):
    run_symmetric(connection, experiment_id, input_file, run_index, "cryptography", "AES-256-CBC",
        crypto_aes_gen_key, crypto_aes_enc_file, crypto_aes_dec_file, CRYPTOGRAPHY_ENC_FILE, CRYPTOGRAPHY_DEC_FILE)


def run_cryptography_asymmetric(connection, experiment_id, run_index):
    run_asymmetric(connection, experiment_id, run_index, "cryptography", "RSA-OAEP",
        crypto_aes_gen_key, crypto_rsa_gen_keys, crypto_rsa_enc, crypto_rsa_dec)


def run_cryptography_hash(connection, experiment_id, input_file, run_index):
    run_hash(connection, experiment_id, input_file, run_index, "cryptography", "SHA-256", crypto_sha256_file)



def run_pycryptodome_symmetric(connection, experiment_id, input_file, run_index):
    run_symmetric(connection, experiment_id, input_file, run_index, "pycryptodome", "AES-256-CBC",
        pycr_aes_gen_key, pycr_aes_enc_file, pycr_aes_dec_file, PYCRYPTODOME_ENC_FILE, PYCRYPTODOME_DEC_FILE)


def run_pycryptodome_asymmetric(connection, experiment_id, run_index):
    run_asymmetric(connection, experiment_id, run_index, "pycryptodome", "RSA-OAEP",
        pycr_aes_gen_key, pycr_rsa_gen_keys, pycr_rsa_enc, pycr_rsa_dec)


def run_pycryptodome_hash(connection, experiment_id, input_file, run_index):
    run_hash(connection, experiment_id, input_file, run_index, "pycryptodome", "SHA-256", pycr_sha256_file)



def run_openssl_symmetric(connection, experiment_id, input_file, run_index):
    run_symmetric(connection, experiment_id, input_file, run_index, "openssl", "AES-256-CBC",
        openssl_aes_gen_key, openssl_aes_enc_file, openssl_aes_dec_file, OPENSSL_ENC_FILE, OPENSSL_DEC_FILE)


def run_openssl_asymmetric(connection, experiment_id, run_index):
    run_asymmetric(connection, experiment_id, run_index, "openssl", "RSA-OAEP",
        openssl_aes_gen_key, openssl_rsa_gen_keys, openssl_rsa_enc, openssl_rsa_dec)


def run_openssl_hash(connection, experiment_id, input_file, run_index):
    run_hash(connection, experiment_id, input_file, run_index, "openssl", "SHA-256", openssl_sha256_file)



def run_pynacl_symmetric(connection, experiment_id, input_file, run_index):
    run_symmetric(connection, experiment_id, input_file, run_index, "PyNaCl", "XChaCha20-Poly1305",
        xchacha_generate_key, xchacha_encrypt_file, xchacha_decrypt_file, PYNACL_ENC_FILE, PYNACL_DEC_FILE)


def run_pynacl_asymmetric(connection, experiment_id, run_index):
    run_asymmetric(connection, experiment_id, run_index, "PyNaCl", "Curve25519-Box",
        xchacha_generate_key, curve_generate_keys, curve_encrypt, curve_decrypt)


def run_pynacl_hash(connection, experiment_id, input_file, run_index):
    run_hash(connection, experiment_id, input_file, run_index, "PyNaCl", "BLAKE2b", blake2b_hash_file)
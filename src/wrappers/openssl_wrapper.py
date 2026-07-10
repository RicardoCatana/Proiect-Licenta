import os
import shutil
import subprocess
from pathlib import Path

KEYS_DIR = Path("data/keys/openssl")
RSA_KEY_SIZE = 2048

PRIVATE_KEY_FILE = KEYS_DIR / f"private_{RSA_KEY_SIZE}.pem"
PUBLIC_KEY_FILE = KEYS_DIR / f"public_{RSA_KEY_SIZE}.pem"


def _get_openssl_bin():
    openssl_bin = os.environ.get("OPENSSL_BIN", "openssl")
    if shutil.which(openssl_bin):
        return openssl_bin

    raise FileNotFoundError("OpenSSL not found. Please install openssl.")


def _run_openssl_command(args, input_data=None):
    result = subprocess.run(
        [_get_openssl_bin()] + args,
        input=input_data,
        capture_output=True,
        check=True,
    )
    return result.stdout


def _run_openssl_file_command(args):
    subprocess.run(
        [_get_openssl_bin()] + args,
        capture_output=True,
        check=True,
    )


# =============== AES (SIMETRIC) ===============

def aes_generate_key():
    return os.urandom(32)


def aes_encrypt(key, plaintext: bytes):
    iv = os.urandom(16)

    ciphertext = _run_openssl_command(
        [
            "enc",
            "-aes-256-cbc",
            "-K", key.hex(),
            "-iv", iv.hex(),
        ], input_data=plaintext)
    return iv + ciphertext


def aes_decrypt(key, data: bytes):
    iv = data[:16]
    ciphertext = data[16:]

    plaintext = _run_openssl_command(
        [
            "enc",
            "-aes-256-cbc",
            "-d",
            "-K", key.hex(),
            "-iv", iv.hex()
        ], input_data=ciphertext)
    return plaintext

def aes_encrypt_file(key, input_file, output_file):
    iv = os.urandom(16)
    temp_output_file = output_file.with_suffix(output_file.suffix + ".tmp")

    _run_openssl_file_command([
        "enc",
        "-aes-256-cbc",
        "-K", key.hex(),
        "-iv", iv.hex(),
        "-in", str(input_file),
        "-out", str(temp_output_file),
    ])

    output_file.write_bytes(iv + temp_output_file.read_bytes())
    temp_output_file.unlink(missing_ok=True)

def aes_decrypt_file(key, input_file, output_file):
    data = input_file.read_bytes()
    iv = data[:16]
    ciphertext = data[16:]
    temp_input_file = input_file.with_suffix(input_file.suffix + ".tmp")

    try:
        temp_input_file.write_bytes(ciphertext)
        _run_openssl_file_command([
            "enc",
            "-aes-256-cbc",
            "-d",
            "-K", key.hex(),
            "-iv", iv.hex(),
            "-in", str(temp_input_file),
            "-out", str(output_file),
        ])
    finally:
        temp_input_file.unlink(missing_ok=True)


# =============== RSA (ASIMETRIC) ===============
def rsa_generate_keys():
    KEYS_DIR.mkdir(parents=True, exist_ok=True)

    _run_openssl_command([
        "genpkey",
        "-algorithm", "RSA",
        "-pkeyopt", f"rsa_keygen_bits:{RSA_KEY_SIZE}",
        "-out", str(PRIVATE_KEY_FILE)
    ])

    _run_openssl_command([
        "pkey",
        "-in", str(PRIVATE_KEY_FILE),
        "-pubout",
        "-out", str(PUBLIC_KEY_FILE)
    ])

    return PRIVATE_KEY_FILE, PUBLIC_KEY_FILE


def rsa_encrypt(public_key_path, data: bytes):
    return _run_openssl_command(
        [
            "pkeyutl",
            "-encrypt",
            "-pubin",
            "-inkey", str(public_key_path),
            "-pkeyopt", "rsa_padding_mode:oaep",
            "-pkeyopt", "rsa_oaep_md:sha256",
            "-pkeyopt", "rsa_mgf1_md:sha256"
        ], input_data=data)


def rsa_decrypt(private_key_path, data: bytes):
    return _run_openssl_command(
        [
            "pkeyutl",
            "-decrypt",
            "-inkey", str(private_key_path),
            "-pkeyopt", "rsa_padding_mode:oaep",
            "-pkeyopt", "rsa_oaep_md:sha256",
            "-pkeyopt", "rsa_mgf1_md:sha256"
        ], input_data=data)


# =============== HASH ===============
def sha256_hash(data: bytes):
    return _run_openssl_command(
        ["dgst", "-sha256", "-binary"], input_data=data)

def sha256_hash_file(input_file):
    return _run_openssl_file_command([
        "dgst",
        "-sha256",
        "-binary",
        str(input_file),
    ])
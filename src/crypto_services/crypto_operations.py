import base64
import binascii
from cryptography.hazmat.primitives import serialization
from src.wrappers.cryptography_wrapper import (aes_decrypt, aes_encrypt,
    aes_generate_key, rsa_decrypt, rsa_encrypt, rsa_generate_keys)


def generate_symmetric_key_base64():
    return encode_base64(aes_generate_key())


def encrypt_symmetric_data(plaintext_bytes, key_b64=''):
    key_bytes = decode_base64_value(key_b64, 'cheia') if key_b64.strip() else aes_generate_key()
    validate_symmetric_key(key_bytes)
    ciphertext_bytes = aes_encrypt(key_bytes, plaintext_bytes)
    return {
        'ciphertext_bytes': ciphertext_bytes,
        'key_b64': encode_base64(key_bytes),
        'iv_note': 'IV-ul este inclus automat în textul criptat.',
    }


def decrypt_symmetric_data(ciphertext_bytes, key_b64):
    key_bytes = decode_base64_value(key_b64, 'cheia')
    validate_symmetric_key(key_bytes)
    try:
        if len(ciphertext_bytes) <= 16:
            raise ValueError('Textul criptat nu are un format valid.')

        return aes_decrypt(key_bytes, ciphertext_bytes)
    except Exception as exc:
        raise ValueError('Cheia sau textul criptat nu sunt valide pentru AES-256-CBC.') from exc


def encrypt_hybrid_data(plaintext_bytes):
    private_key, public_key = rsa_generate_keys()
    symmetric_key = aes_generate_key()
    ciphertext_bytes = aes_encrypt(symmetric_key, plaintext_bytes)
    encrypted_key_bytes = rsa_encrypt(public_key, symmetric_key)

    return {
        'ciphertext_bytes': ciphertext_bytes,
        'encrypted_key_bytes': encrypted_key_bytes,
        'private_key_pem': serialize_private_key(private_key),
    }


def decrypt_hybrid_data(ciphertext_bytes, encrypted_key_bytes, private_key_pem):
    if not encrypted_key_bytes:
        raise ValueError('Încarcă fișierul care conține cheia AES criptată.')
    if not private_key_pem:
        raise ValueError('Încarcă fișierul care conține cheia privată RSA.')

    try:
        private_key = load_private_key(private_key_pem)
        symmetric_key = rsa_decrypt(private_key, encrypted_key_bytes)
        validate_symmetric_key(symmetric_key)

        if len(ciphertext_bytes) <= 16:
            raise ValueError('Fișierul criptat nu are un format valid.')

        return aes_decrypt(symmetric_key, ciphertext_bytes)
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError('Fișierul criptat, cheia AES criptată sau cheia privată RSA nu sunt valide.') from exc


def serialize_private_key(private_key):
    return private_key.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=serialization.NoEncryption(),
    )


def load_private_key(private_key_pem):
    try:
        return serialization.load_pem_private_key(private_key_pem, password=None)
    except Exception as exc:
        raise ValueError('Cheia privată trebuie să fie în format PEM valid.') from exc


def validate_symmetric_key(key_bytes):
    if len(key_bytes) != 32:
        raise ValueError('Cheia pentru AES-256-CBC trebuie să aibă 32 de bytes după decodarea Base64.')


def encode_base64(value):
    return base64.b64encode(value).decode('utf-8')


def decode_base64_value(value, field_name):
    if value is None or not value.strip():
        raise ValueError(f'Introdu {field_name}.')

    try:
        return base64.b64decode(value.strip(), validate=True)
    except (binascii.Error, ValueError) as exc:
        raise ValueError(f'{field_name.capitalize()} trebuie să fie în format Base64 valid.') from exc
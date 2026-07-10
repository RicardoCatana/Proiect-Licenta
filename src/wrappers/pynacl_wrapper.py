import nacl.utils
from nacl.secret import Aead
from nacl.public import PrivateKey, PublicKey, Box
from nacl.hash import blake2b
from nacl.encoding import RawEncoder

# =============== XCHACHA20-POLY1305 (SIMETRIC) ===============
def xchacha_generate_key():
    return nacl.utils.random(Aead.KEY_SIZE)

def xchacha_encrypt(key, data):
    box = Aead(key)
    encrypted = box.encrypt(data)
    return bytes(encrypted)

def xchacha_decrypt(key, encrypted):
    box = Aead(key)
    return box.decrypt(encrypted)

def xchacha_encrypt_file(key, input_file, output_file):
    plaintext = input_file.read_bytes()
    ciphertext = xchacha_encrypt(key, plaintext)
    output_file.write_bytes(ciphertext)

def xchacha_decrypt_file(key, input_file, output_file):
    ciphertext = input_file.read_bytes()
    plaintext = xchacha_decrypt(key, ciphertext)
    output_file.write_bytes(plaintext)


# =============== CURVE25519-BOX (ASIMETRIC) ===============
def curve_generate_keys():
    private_key = PrivateKey.generate()
    public_key = private_key.public_key
    return private_key, public_key

def curve_encrypt(public_key, data):
    ephemeral_private = PrivateKey.generate()
    box = Box(ephemeral_private, public_key)
    encrypted = box.encrypt(data)
    return ephemeral_private.public_key.encode() + bytes(encrypted)

def curve_decrypt(private_key, encrypted):
    eph_pub_key_bytes = encrypted[:32]
    ciphertext = encrypted[32:]

    eph_pub_key = PublicKey(eph_pub_key_bytes)
    box = Box(private_key, eph_pub_key)

    return box.decrypt(ciphertext)


# =============== HASH ===============
def blake2b_hash(data):
    return blake2b(data, encoder=RawEncoder)

def blake2b_hash_file(input_file):
    data = input_file.read_bytes()
    return blake2b_hash(data)
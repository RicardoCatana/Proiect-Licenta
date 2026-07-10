from Crypto.Cipher import AES, PKCS1_OAEP
from Crypto.Random import get_random_bytes
from Crypto.Util.Padding import pad, unpad
from Crypto.PublicKey import RSA
from Crypto.Hash import SHA256

# =============== AES (SIMETRIC) ===============
def aes_generate_key():
    return get_random_bytes(32)

def aes_encrypt(key, data):
    iv = get_random_bytes(16)
    cipher = AES.new(key, AES.MODE_CBC, iv)
    encrypted = cipher.encrypt(pad(data, AES.block_size))
    return iv + encrypted

def aes_decrypt(key, encrypted):
    iv = encrypted[:16]
    ciphertext = encrypted[16:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    decrypted = unpad(cipher.decrypt(ciphertext), AES.block_size)
    return decrypted

def aes_encrypt_file(key, input_file, output_file):
    plaintext = input_file.read_bytes()
    ciphertext = aes_encrypt(key, plaintext)
    output_file.write_bytes(ciphertext)

def aes_decrypt_file(key, input_file, output_file):
    ciphertext = input_file.read_bytes()
    plaintext = aes_decrypt(key, ciphertext)
    output_file.write_bytes(plaintext)


# ================= RSA (ASIMETRIC) =================
def rsa_generate_keys():
    key = RSA.generate(2048)
    private_key = key
    public_key = key.publickey()
    return private_key, public_key

def rsa_encrypt(public_key, data):
    cipher = PKCS1_OAEP.new(public_key, hashAlgo=SHA256)
    return cipher.encrypt(data)

def rsa_decrypt(private_key, data):
    cipher = PKCS1_OAEP.new(private_key, hashAlgo=SHA256)
    return cipher.decrypt(data)


# ================= HASH =================
def sha256_hash(data):
    h = SHA256.new()
    h.update(data)
    return h.digest()

def sha256_hash_file(input_file):
    data = input_file.read_bytes()
    return sha256_hash(data)
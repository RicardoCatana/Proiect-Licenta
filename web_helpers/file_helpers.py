import io
import zipfile
from flask import send_file
from werkzeug.utils import secure_filename
from src.crypto_services.crypto_operations import decrypt_hybrid_data, encrypt_hybrid_data


def build_file_page_state(encrypt_error='', decrypt_error=''):
    return {
        'encrypt_error': encrypt_error,
        'decrypt_error': decrypt_error,
    }


def handle_encrypt_file(form_data, files):
    page_state = build_file_page_state()

    uploaded_file = files.get('file')
    error = validate_uploaded_file(uploaded_file, 'Selectează fișierul pe care vrei să îl criptezi.')
    if error:
        page_state['encrypt_error'] = error
        return None, error, page_state

    filename = secure_filename(uploaded_file.filename)

    try:
        result = encrypt_hybrid_data(uploaded_file.read())
    except ValueError as exc:
        page_state['encrypt_error'] = str(exc)
        return None, str(exc), page_state

    archive_buffer = io.BytesIO()
    with zipfile.ZipFile(archive_buffer, 'w', zipfile.ZIP_DEFLATED) as archive_file:
        archive_file.writestr(f'{filename}.enc', result['ciphertext_bytes'])
        archive_file.writestr(f'{filename}.encrypted_key.bin', result['encrypted_key_bytes'])
        archive_file.writestr(f'{filename}.private_key.pem', result['private_key_pem'])

    archive_buffer.seek(0)

    response = send_file(
        archive_buffer,
        mimetype='application/zip',
        as_attachment=True,
        download_name=f'{filename}.hybrid.encrypted.zip',
    )

    return response, '', page_state


def handle_decrypt_file(form_data, files):
    page_state = build_file_page_state()

    encrypted_file = files.get('enc_file')
    error = validate_uploaded_file(encrypted_file, 'Selectează fișierul criptat.')
    if error:
        page_state['decrypt_error'] = error
        return None, error, page_state

    encrypted_key_file = files.get('encrypted_key_file')
    error = validate_uploaded_file(encrypted_key_file, 'Selectează fișierul cu cheia AES criptată.')
    if error:
        page_state['decrypt_error'] = error
        return None, error, page_state

    private_key_file = files.get('private_key_file')
    error = validate_uploaded_file(private_key_file, 'Selectează fișierul cu cheia privată RSA.')
    if error:
        page_state['decrypt_error'] = error
        return None, error, page_state

    encrypted_filename = secure_filename(encrypted_file.filename)

    try:
        decrypted_bytes = decrypt_hybrid_data(
            encrypted_file.read(),
            encrypted_key_file.read(),
            private_key_file.read(),
        )
    except ValueError as exc:
        page_state['decrypt_error'] = str(exc)
        return None, str(exc), page_state

    response = send_file(
        io.BytesIO(decrypted_bytes),
        as_attachment=True,
        download_name=build_decrypted_filename(encrypted_filename),
    )

    return response, '', page_state


def validate_uploaded_file(uploaded_file, missing_message):
    if uploaded_file is None or not uploaded_file.filename:
        return missing_message

    filename = secure_filename(uploaded_file.filename)
    if not filename:
        return 'Numele fișierului nu este valid.'

    return ''


def build_decrypted_filename(encrypted_filename):
    if encrypted_filename.endswith('.enc'):
        filename = encrypted_filename[:-4]
    else:
        filename = f'decrypted_{encrypted_filename}'

    return filename or 'fisier_decriptat'
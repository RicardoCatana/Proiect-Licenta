from src.crypto_services.crypto_operations import (decode_base64_value, decrypt_symmetric_data,
    encode_base64, encrypt_symmetric_data, generate_symmetric_key_base64)


def build_empty_message_state():
    return {
        'message': '',
        'ciphertext_b64': '',
        'iv_note': '',
        'symmetric_key_b64': '',
        'decrypt_ciphertext': '',
        'decrypt_key_b64': '',
        'plaintext': '',
        'encrypt_error': '',
        'decrypt_error': '',
    }


def build_message_page_state(request_method, form_data):
    state = build_empty_message_state()

    if request_method != 'POST':
        return state

    for field_name in [
        'message',
        'ciphertext_b64',
        'iv_note',
        'symmetric_key_b64',
        'decrypt_ciphertext',
        'decrypt_key_b64',
    ]:
        state[field_name] = form_data.get(field_name, '')

    action = form_data.get('action', '')

    if action == 'generate_key':
        handle_generate_key(state)
    elif action == 'encrypt':
        handle_encrypt_message(state)
    elif action == 'decrypt':
        handle_decrypt_message(state)

    return state


def handle_generate_key(state):
    try:
        state['symmetric_key_b64'] = generate_symmetric_key_base64()
    except ValueError as exc:
        state['encrypt_error'] = str(exc)


def handle_encrypt_message(state):
    try:
        message = state['message']
        if not message or not message.strip():
            raise ValueError('Introdu un mesaj pentru criptare.')

        encrypted_data = encrypt_symmetric_data(
            message.encode('utf-8'),
            state['symmetric_key_b64'],
        )

        state['ciphertext_b64'] = encode_base64(encrypted_data['ciphertext_bytes'])
        state['symmetric_key_b64'] = encrypted_data['key_b64']
        state['iv_note'] = encrypted_data['iv_note']
    except ValueError as exc:
        state['encrypt_error'] = str(exc)


def handle_decrypt_message(state):
    try:
        ciphertext_b64 = state['decrypt_ciphertext']
        if not ciphertext_b64 or not ciphertext_b64.strip():
            raise ValueError('Introdu textul criptat pentru decriptare.')

        ciphertext_bytes = decode_base64_value(ciphertext_b64, 'textul criptat')
        plaintext_bytes = decrypt_symmetric_data(
            ciphertext_bytes,
            state['decrypt_key_b64'],
        )

        try:
            state['plaintext'] = plaintext_bytes.decode('utf-8')
        except UnicodeDecodeError as exc:
            raise ValueError('Mesajul decriptat nu este text UTF-8 valid.') from exc
    except ValueError as exc:
        state['decrypt_error'] = str(exc)
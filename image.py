from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
from PIL import Image
import os

def pad(data):
    # Pad data to 16 bytes for AES compatibility
    while len(data) % 16 != 0:
        data += b' '
    return data

def encrypt_image(input_image_path, output_encrypted_path, key):
    with open(input_image_path, 'rb') as file:
        image_data = file.read()

    cipher = AES.new(key, AES.MODE_EAX)
    ciphertext, tag = cipher.encrypt_and_digest(pad(image_data))

    with open(output_encrypted_path, 'wb') as file:
        file.write(cipher.nonce + ciphertext)

    print(f"✅ Image encrypted: {output_encrypted_path}")

def decrypt_image(encrypted_file_path, output_image_path, key):
    with open(encrypted_file_path, 'rb') as file:
        nonce = file.read(16)
        ciphertext = file.read()

    cipher = AES.new(key, AES.MODE_EAX, nonce=nonce)
    decrypted_data = cipher.decrypt(ciphertext).rstrip(b' ')

    with open(output_image_path, 'wb') as file:
        file.write(decrypted_data)

    print(f"✅ Image decrypted: {output_image_path}")

# Main Execution
if __name__ == "__main__":
    key = get_random_bytes(16)

    encrypt_image("original_image.png", "encrypted_image.enc", key)
    decrypt_image("encrypted_image.enc", "decrypted_image.png", key)

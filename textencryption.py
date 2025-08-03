import tkinter as tk
from tkinter import messagebox
from Crypto.Cipher import AES, DES
from Crypto.Random import get_random_bytes
import rsa
import base64

# Generate global keys once per session
aes_key = get_random_bytes(16)
des_key = get_random_bytes(8)
(public_key, private_key) = rsa.newkeys(512)

def encrypt_text():
    text = input_field.get()

    if method_var.get() == "AES":
        cipher = AES.new(aes_key, AES.MODE_EAX)
        ciphertext, tag = cipher.encrypt_and_digest(text.encode())
        result = base64.b64encode(cipher.nonce + ciphertext).decode()

    elif method_var.get() == "DES":
        cipher = DES.new(des_key, DES.MODE_EAX)
        ciphertext, tag = cipher.encrypt_and_digest(text.encode())
        result = base64.b64encode(cipher.nonce + ciphertext).decode()

    elif method_var.get() == "RSA":
        encrypted = rsa.encrypt(text.encode(), public_key)
        result = base64.b64encode(encrypted).decode()

    else:
        result = "Select a method!"

    output_field.delete(0, tk.END)
    output_field.insert(0, result)

def decrypt_text():
    encrypted_text = output_field.get()

    try:
        if method_var.get() == "AES":
            decoded = base64.b64decode(encrypted_text)
            nonce = decoded[:16]
            ciphertext = decoded[16:]
            cipher = AES.new(aes_key, AES.MODE_EAX, nonce=nonce)
            result = cipher.decrypt(ciphertext).decode()

        elif method_var.get() == "DES":
            decoded = base64.b64decode(encrypted_text)
            nonce = decoded[:8]
            ciphertext = decoded[8:]
            cipher = DES.new(des_key, DES.MODE_EAX, nonce=nonce)
            result = cipher.decrypt(ciphertext).decode()

        elif method_var.get() == "RSA":
            decoded = base64.b64decode(encrypted_text)
            result = rsa.decrypt(decoded, private_key).decode()

        else:
            result = "Select a method!"

        messagebox.showinfo("Decrypted Text", result)

    except Exception as e:
        messagebox.showerror("Error", f"Decryption failed: {str(e)}")

# GUI Setup
window = tk.Tk()
window.title("Text Encryption App")

tk.Label(window, text="Enter Text:").pack()
input_field = tk.Entry(window, width=50)
input_field.pack()

method_var = tk.StringVar(value="AES")
tk.OptionMenu(window, method_var, "AES", "DES", "RSA").pack()

tk.Button(window, text="Encrypt", command=encrypt_text).pack()

tk.Label(window, text="Encrypted Output:").pack()
output_field = tk.Entry(window, width=50)
output_field.pack()

tk.Button(window, text="Decrypt", command=decrypt_text).pack()

window.mainloop()

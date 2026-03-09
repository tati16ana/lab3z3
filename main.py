import tkinter as tk
from tkinter import filedialog, messagebox
import os
import hashlib
from cryptography.fernet import Fernet
import base64


class App:
    def __init__(self, root):
        self.root = root
        self.root.title("File Encryptor")
        self.root.geometry("600x400")

        self.file = None
        self.password = tk.StringVar()

        self.setup()

    def setup(self):
        tk.Label(self.root, text="Select file:").pack()

        self.entry = tk.Entry(self.root, width=50)
        self.entry.pack()
        tk.Button(self.root, text="Browse", command=self.browse).pack()

        tk.Label(self.root, text="Password:").pack()
        tk.Entry(self.root, textvariable=self.password, show="*").pack()

        tk.Button(self.root, text="Encrypt", command=self.encrypt).pack()
        tk.Button(self.root, text="Decrypt", command=self.decrypt).pack()

        self.status = tk.Label(self.root, text="Ready")
        self.status.pack()

    def browse(self):
        name = filedialog.askopenfilename()
        if name:
            self.file = name
            self.entry.delete(0, tk.END)
            self.entry.insert(0, name)
            self.status.config(text=f"File: {os.path.basename(name)}")

    def get_key(self):
        if not self.password.get():
            raise Exception("No password!")
        hash_val = hashlib.sha256(self.password.get().encode()).digest()
        return base64.urlsafe_b64encode(hash_val)

    def encrypt(self):
        try:
            with open(self.file, 'rb') as f:
                data = f.read()

            key = self.get_key()
            cipher = Fernet(key)
            encrypted = cipher.encrypt(data)

            new_name = self.file + ".crypto"
            with open(new_name, 'wb') as f:
                f.write(encrypted)

            self.status.config(text="Encrypted!")
            messagebox.showinfo("OK", "Done")

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def decrypt(self):
        try:
            with open(self.file, 'rb') as f:
                data = f.read()

            key = self.get_key()
            cipher = Fernet(key)
            decrypted = cipher.decrypt(data)

            new_name = self.file.replace(".crypto", "") + ".decrypted"
            with open(new_name, 'wb') as f:
                f.write(decrypted)

            self.status.config(text="Decrypted!")
            messagebox.showinfo("OK", "Done")

        except Exception as e:
            messagebox.showerror("Error", "Wrong password or corrupted file")


if __name__ == "__main__":
    window = tk.Tk()
    app = App(window)
    window.mainloop()
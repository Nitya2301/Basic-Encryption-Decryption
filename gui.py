from encryption import encrypt
from decryption import decrypt

import customtkinter as ctk
from tkinter import messagebox

# -----------------------------
# Appearance
# -----------------------------

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

# -----------------------------
# Main Window
# -----------------------------

app = ctk.CTk()
app.title("Basic Encryption & Decryption")
app.geometry("800x650")
app.resizable(False, False)




# -----------------------------
# Button Functions
# -----------------------------

def encrypt_button():

    text = text_entry.get("1.0", "end").strip()

    if text == "":
        messagebox.showerror("Error", "Please enter some text.")
        return

    try:
        shift = int(shift_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Shift key must be a number.")
        return

    result = encrypt(text, shift)

    output_box.delete("1.0", "end")
    output_box.insert("end", result)


def decrypt_button():

    text = output_box.get("1.0", "end").strip()

    if text == "":
        messagebox.showerror("Error", "Nothing to decrypt.")
        return

    try:
        shift = int(shift_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Shift key must be a number.")
        return

    result = decrypt(text, shift)

    output_box.delete("1.0", "end")
    output_box.insert("end", result)


def clear_button():

    text_entry.delete("1.0", "end")

    output_box.delete("1.0", "end")

    shift_entry.delete(0, "end")

    shift_entry.insert(0, "3")


# -----------------------------
# Title
# -----------------------------

title = ctk.CTkLabel(
    app,
    text="🔐 Basic Encryption & Decryption",
    font=("Arial", 30, "bold")
)

title.pack(pady=20)

# -----------------------------
# Input Label
# -----------------------------

input_label = ctk.CTkLabel(
    app,
    text="Enter Text",
    font=("Arial", 18)
)

input_label.pack()

# -----------------------------
# Input Text Box
# -----------------------------

text_entry = ctk.CTkTextbox(
    app,
    width=650,
    height=120
)

text_entry.pack(pady=10)

# -----------------------------
# Shift Key
# -----------------------------

shift_label = ctk.CTkLabel(
    app,
    text="Shift Key",
    font=("Arial", 18)
)

shift_label.pack()

shift_entry = ctk.CTkEntry(
    app,
    width=120,
    justify="center"
)

shift_entry.insert(0, "3")

shift_entry.pack(pady=10)

# -----------------------------
# Buttons
# -----------------------------

button_frame = ctk.CTkFrame(app)

button_frame.pack(pady=20)

encrypt_btn = ctk.CTkButton(
    button_frame,
    text="Encrypt",
    width=140,
    command=encrypt_button
)

encrypt_btn.grid(row=0, column=0, padx=10)

decrypt_btn = ctk.CTkButton(
    button_frame,
    text="Decrypt",
    width=140,
    command=decrypt_button
)

decrypt_btn.grid(row=0, column=1, padx=10)

clear_btn = ctk.CTkButton(
    button_frame,
    text="Clear",
    width=140,
    command=clear_button
)

clear_btn.grid(row=0, column=2, padx=10)

# -----------------------------
# Output Label
# -----------------------------

output_label = ctk.CTkLabel(
    app,
    text="Output",
    font=("Arial", 18)
)

output_label.pack()

# -----------------------------
# Output Text Box
# -----------------------------

output_box = ctk.CTkTextbox(
    app,
    width=650,
    height=120
)

output_box.pack(pady=10)

# -----------------------------
# Run Application
# -----------------------------

app.mainloop()
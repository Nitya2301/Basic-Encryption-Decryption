# 🔐 Basic Encryption & Decryption Tool

A Python-based application that implements the **Caesar Cipher** algorithm to encrypt and decrypt text. The project includes both a **Command Line Interface (CLI)** and a **Graphical User Interface (GUI)** built with **CustomTkinter**.

---

## 📌 Project Overview

The Basic Encryption & Decryption Tool demonstrates how the Caesar Cipher works by shifting alphabetic characters using a user-defined key. It is a beginner-friendly cybersecurity project that introduces the concepts of classical cryptography and secure text transformation.

---

## ✨ Features

- 🔒 Encrypt plain text using Caesar Cipher
- 🔓 Decrypt encrypted text
- 🔑 User-defined shift key
- 🖥️ Graphical User Interface (GUI)
- 💻 Command Line Interface (CLI)
- 🔤 Supports uppercase and lowercase letters
- 🔢 Preserves numbers, spaces, and special characters
- ⚠️ Input validation for invalid shift values
- 🧩 Modular code structure

---

## 🛠️ Technologies Used

- Python 3
- CustomTkinter
- Tkinter

---

## 📁 Project Structure

```
Basic-Encryption-Decryption/
│
├── encryption.py        # Encryption logic
├── decryption.py        # Decryption logic
├── main.py              # Command Line Interface
├── gui.py               # Graphical User Interface
├── requirements.txt
├── README.md
├── .gitignore
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/Basic-Encryption-Decryption.git
```

### 2. Navigate to the project folder

```bash
cd Basic-Encryption-Decryption
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Project

### Run GUI

```bash
python gui.py
```

### Run CLI Version

```bash
python main.py
```

---


## 📖 How It Works

The Caesar Cipher encrypts text by shifting each alphabetic character by a fixed number of positions.

Example (Shift = 3)

```
Plain Text : HELLO
Encrypted : KHOOR
Decrypted : HELLO
```

Characters that are not letters (numbers, spaces, punctuation, and symbols) remain unchanged.

---

## 🧪 Example

### Input

```
Text  : Hello World
Shift : 3
```

### Output

```
Encrypted : Khoor Zruog
Decrypted : Hello World
```

---

## 🎯 Learning Outcomes

Through this project, I learned:

- Fundamentals of Caesar Cipher encryption
- Encryption and decryption algorithms
- ASCII character manipulation using `ord()` and `chr()`
- Modular programming in Python
- Building desktop GUI applications using CustomTkinter
- Exception handling and input validation
- Organizing Python projects for maintainability

---

## 🚀 Future Improvements

- Copy encrypted text to clipboard
- Save output to a text file
- Dark/Light mode toggle
- Support for additional classical ciphers
- File encryption and decryption

---

## 👨‍💻 Author

**Nitya Yadav**

Cybersecurity Enthusiast | Python Developer

Internship Project completed as part of the DecodeLabs Cybersecurity Internship.
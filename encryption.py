def encrypt(text, shift):
    encrypted_text = ""

    for char in text:
        if char.isupper():
            position = ord(char) - ord('A')
            encrypted_text += chr((position + shift) % 26 + ord('A'))

        elif char.islower():
            position = ord(char) - ord('a')
            encrypted_text += chr((position + shift) % 26 + ord('a'))

        else:
            encrypted_text += char

    return encrypted_text
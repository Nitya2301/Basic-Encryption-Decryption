def decrypt(text, shift):
    decrypted_text = ""

    for char in text:
        if char.isupper():
            position = ord(char) - ord('A')
            decrypted_text += chr((position - shift) % 26 + ord('A'))

        elif char.islower():
            position = ord(char) - ord('a')
            decrypted_text += chr((position - shift) % 26 + ord('a'))

        else:
            decrypted_text += char

    return decrypted_text
from encryption import encrypt
from decryption import decrypt


while True:

    print("\n========== Basic Encryption Tool ==========")
    print("1. Encrypt Text")
    print("2. Decrypt Text")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        text = input("Enter text: ")

        shift = int(input("Enter shift key: "))

        encrypted = encrypt(text, shift)

        print("\nEncrypted Text:", encrypted)

    elif choice == "2":

        text = input("Enter encrypted text: ")

        shift = int(input("Enter shift key: "))

        decrypted = decrypt(text, shift)

        print("\nDecrypted Text:", decrypted)

    elif choice == "3":

        print("\nThank you for using the program.")
        break

    else:

        print("\nInvalid Choice!")
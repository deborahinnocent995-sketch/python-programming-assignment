# Caesar Cipher Program

def encrypt(message, shift):
    """Encrypt a message using Caesar Cipher."""
    result = ""
    for char in message:
        if char.isalpha():
            # Determine base (uppercase or lowercase)
            base = ord('A') if char.isupper() else ord('a')
            # Shift the character and wrap around using modulo
            encrypted_char = chr((ord(char) - base + shift) % 26 + base)
            result += encrypted_char
        else:
            # Preserve spaces and non-alphabetic characters
            result += char
    return result

def decrypt(message, shift):
    """Decrypt a message using Caesar Cipher."""
    # Decrypting is just encrypting with the opposite shift
    return encrypt(message, -shift)

def main():
    """Main function to run the Caesar Cipher program."""
    print("=" * 40)
    print("      Caesar Cipher Program")
    print("=" * 40)

    while True:
        print("\n1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")

        choice = input("\nSelect option (1/2/3): ").strip()

        if choice == "1":
            message = input("Enter message: ")
            shift = int(input("Enter shift value: "))
            encrypted = encrypt(message, shift)
            print(f"Encrypted message: {encrypted}")

        elif choice == "2":
            message = input("Enter encrypted message: ")
            shift = int(input("Enter shift value: "))
            decrypted = decrypt(message, shift)
            print(f"Decrypted message: {decrypted}")

        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please select 1, 2, or 3.")

main()

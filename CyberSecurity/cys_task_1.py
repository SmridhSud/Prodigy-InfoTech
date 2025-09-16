def caesar_cipher(text, shift, mode='encrypt'):
    result = ""
    
    # Adjust shift for decryption
    if mode == 'decrypt':
        shift = -shift
    
    for char in text:
        if char.isalpha():
            # Keep case (uppercase/lowercase)
            start = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - start + shift) % 26 + start)
        else:
            # Leave non-alphabet characters unchanged
            result += char
    
    return result


# Main program
if __name__ == "__main__":
    print("=== Caesar Cipher ===")
    message = input("Enter your message: ")
    shift = int(input("Enter shift value (e.g., 3): "))
    choice = input("Do you want to (E)ncrypt or (D)ecrypt? ").strip().lower()

    if choice.startswith('e'):
        encrypted = caesar_cipher(message, shift, mode='encrypt')
        print("Encrypted Message:", encrypted)
    elif choice.startswith('d'):
        decrypted = caesar_cipher(message, shift, mode='decrypt')
        print("Decrypted Message:", decrypted)
    else:
        print("Invalid choice! Please enter E or D.")

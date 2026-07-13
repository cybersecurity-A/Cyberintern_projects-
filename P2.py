"""
Cyber Security - Project 2: Basic Encryption & Decryption
DecodeLabs Industrial Training Kit (Batch 2026)

Goal:
    Implement a simple, reversible encryption technique (Caesar Cipher)
    that can encrypt user text and correctly decrypt it back to the
    original plaintext.

Key Requirements covered:
    1. Encrypt user text using a basic logic (Caesar cipher)
    2. Decrypt the encrypted text
    3. Display both encrypted and decrypted output
    4. Handle edge cases (spaces, punctuation, numbers, upper/lower case)
    5. Allow the user to choose their own shift key (bonus feature)
"""

def encrypt(text: str, shift: int) -> str:
    """
    Encrypts the given text using a Caesar Cipher shift.

    Formula (IPO Model - Process step):
        E_n(x) = (x + n) % 26

    Only alphabetic characters are shifted. Spaces, numbers, and
    punctuation are left unchanged (edge case handling).
    """
    result = []
    shift = shift % 26  # normalize shift so it always stays in a valid range

    for char in text:
        if char.isupper():
            base = ord('A')
            new_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(new_char)
        elif char.islower():
            base = ord('a')
            new_char = chr((ord(char) - base + shift) % 26 + base)
            result.append(new_char)
        else:
            # Non-alphabetic characters (spaces, punctuation, digits) stay as-is
            result.append(char)

    return "".join(result)


def decrypt(text: str, shift: int) -> str:
    """
    Decrypts text that was encrypted with the Caesar Cipher.

    Formula (Reverse Engineering step):
        D_n(x) = (x - n) % 26

    Since the Caesar cipher is symmetric, decryption is simply
    encryption with the negative of the same shift key.
    """
    return encrypt(text, -shift)


def get_valid_shift() -> int:
    """Prompts the user for a shift key and validates the input."""
    while True:
        raw_value = input("Enter shift key (an integer, e.g. 3): ").strip()
        try:
            return int(raw_value)
        except ValueError:
            print("Invalid input. Please enter a whole number (e.g. 3, 5, -2).")


def main():
    print("=" * 50)
    print("   DecodeLabs Cybersecurity Analyst Portal")
    print("   Project 2: Basic Encryption & Decryption")
    print("=" * 50)

    plaintext = input("\nEnter the text you want to encrypt: ")
    shift = get_valid_shift()

    encrypted_text = encrypt(plaintext, shift)
    decrypted_text = decrypt(encrypted_text, shift)

    print("\n--- RESULTS ---")
    print(f"Original Text : {plaintext}")
    print(f"Shift Key     : {shift}")
    print(f"Encrypted Text: {encrypted_text}")
    print(f"Decrypted Text: {decrypted_text}")

    # Verification check to prove the process is fully reversible
    if decrypted_text == plaintext:
        print("\n[OK] Decryption successfully matches the original plaintext.")
    else:
        print("\n[ERROR] Decryption mismatch — check your logic.")


if __name__ == "__main__":
    main()
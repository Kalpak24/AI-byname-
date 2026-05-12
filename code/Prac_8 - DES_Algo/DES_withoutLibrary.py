# Function to perform XOR operation between two binary strings
def xor(a, b):
    result = ""

    # Compare each bit and perform XOR
    for i in range(len(a)):
        result += str(int(a[i]) ^ int(b[i]))

    return result


# Function for encryption
def encrypt(text, key):

    # Split text into left and right halves
    left = text[:4]
    right = text[4:]

    # Perform 4 rounds of encryption
    for i in range(4):

        # Store right half temporarily
        temp = right

        # XOR left half with key
        right = xor(left, key)

        # Swap halves
        left = temp

    # Return encrypted text
    return left + right


# Function for decryption
def decrypt(cipher, key):

    # Split cipher text into left and right halves
    left = cipher[:4]
    right = cipher[4:]

    # Perform 4 rounds of decryption
    for i in range(4):

        # Store left half temporarily
        temp = left

        # XOR right half with key
        left = xor(right, key)

        # Swap halves
        right = temp

    # Return decrypted text
    return left + right


# Original binary plaintext
text = "10101010"

# Secret binary key
key = "11001100"

# Encrypt the plaintext
encrypted = encrypt(text, key)

# Decrypt the encrypted text
decrypted = decrypt(encrypted, key)

# Display results
print("Original Text:", text)
print("Encrypted Text:", encrypted)
print("Decrypted Text:", decrypted)
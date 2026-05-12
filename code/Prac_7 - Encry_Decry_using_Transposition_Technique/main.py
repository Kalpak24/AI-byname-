def encrypt(text):
    even = ""
    odd = ""

    for i in range(len(text)):
        if i % 2 == 0:
            even += text[i]
        else:
            odd += text[i]

    return even + odd


def decrypt(cipher):
    mid = (len(cipher) + 1) // 2
    even = cipher[:mid]
    odd = cipher[mid:]

    text = ""

    for i in range(len(odd)):
        text += even[i]
        text += odd[i]

    if len(even) > len(odd):
        text += even[-1]

    return text


msg = "HELLOWORLD"

encrypted = encrypt(msg)
print("Original Message:", msg)
print("Encrypted Message:", encrypted)

decrypted = decrypt(encrypted)
print("Decrypted Message:", decrypted)


































# Definition

# Transposition Cipher is an encryption technique in which the positions of characters in the 
# plaintext are changed without changing the actual characters.

# Working
# 
# Encryption:
#   Divide characters based on position.
#   Store even-position characters separately.
#   Store odd-position characters separately.
#   Combine both to create encrypted text.

# Example:

# HELLOWORLD

# Even positions:

# H L O O L

# Odd positions:

# E L W R D

# Encrypted: HLOOLELWRD

# Decryption:
#   Split encrypted text into two parts.
#   Merge characters alternately.
#   Original message is restored.






# Function for Encryption
# def encrypt(text):
#     # Store even position characters
#     even = ""

#     # Store odd position characters
#     odd = ""

#     # Loop through each character index
#     for i in range(len(text)):

#         # Check if index is even
#         if i % 2 == 0:
#             even += text[i]

#         # Otherwise store in odd string
#         else:
#             odd += text[i]

#     # Return encrypted text
#     return even + odd


# # Function for Decryption
# def decrypt(cipher):

#     # Find midpoint of encrypted text
#     mid = (len(cipher) + 1) // 2

#     # Extract even part
#     even = cipher[:mid]

#     # Extract odd part
#     odd = cipher[mid:]

#     # Empty string for original text
#     text = ""

#     # Merge even and odd characters alternately
#     for i in range(len(odd)):
#         text += even[i]
#         text += odd[i]

#     # Handle extra character for odd length strings
#     if len(even) > len(odd):
#         text += even[-1]

#     # Return original text
#     return text


# # Original message
# msg = "HELLOWORLD"

# # Encrypt the message
# encrypted = encrypt(msg)

# # Display original message
# print("Original Message:", msg)

# # Display encrypted message
# print("Encrypted Message:", encrypted)

# # Decrypt the message
# decrypted = decrypt(encrypted)

# # Display decrypted message
# print("Decrypted Message:", decrypted)
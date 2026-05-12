# pip install pycryptodome

from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

# DES key must be 8 bytes
key = b'8bytekey'

# Create DES cipher
cipher = DES.new(key, DES.MODE_ECB)

message = "HELLOWORLD"

encrypted = cipher.encrypt(pad(message.encode(), DES.block_size))

decrypted = unpad(cipher.decrypt(encrypted), DES.block_size)

print("Original Message:", message)
print("Encrypted Message:", encrypted.hex())
print("Decrypted Message:", decrypted.decode())








































# Definition

# DES (Data Encryption Standard) is a symmetric key encryption algorithm used for secure data encryption and decryption.

# Key Features
# Uses same key for encryption and decryption
# Block size: 64 bits
# Key size: 56 bits (stored as 64 bits with parity)
# Uses 16 rounds of encryption

# Working
#   Plaintext is divided into 64-bit blocks.
#   Initial permutation is applied.
#   Data passes through 16 rounds.
#   Each round uses substitution and permutation.
#   Ciphertext is produced.
#   Reverse process decrypts data.
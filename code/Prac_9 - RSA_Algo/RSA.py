# pip install rsa

import rsa

# Generate public and private keys
public_key, private_key = rsa.newkeys(512)

message = "HELLO"

encrypted = rsa.encrypt(message.encode(), public_key)

decrypted = rsa.decrypt(encrypted, private_key)

print("Using Library RSA")
print("Original Message:", message)
print("Encrypted Message:", encrypted)
print("Decrypted Message:", decrypted.decode())
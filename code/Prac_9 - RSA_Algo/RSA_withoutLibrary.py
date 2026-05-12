# Function to find GCD
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


# Function to find modular inverse
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d


# Choose prime numbers
p = 3
q = 11

# Calculate n
n = p * q

# Calculate phi
phi = (p - 1) * (q - 1)

# Choose public key
e = 2
while e < phi:
    if gcd(e, phi) == 1:
        break
    e += 1

# Find private key
d = mod_inverse(e, phi)

msg = 7

encrypted = (msg ** e) % n

decrypted = (encrypted ** d) % n

print("Public Key:", (e, n))
print("Private Key:", (d, n))
print("Original Message:", msg)
print("Encrypted Message:", encrypted)
print("Decrypted Message:", decrypted)








































# Function to find GCD
# def gcd(a, b):
#     while b != 0:
#         a, b = b, a % b
#     return a


# # Function to find modular inverse
# def mod_inverse(e, phi):
#     for d in range(1, phi):
#         if (e * d) % phi == 1:
#             return d


# # Choose prime numbers
# p = 3
# q = 11

# # Calculate n
# n = p * q

# # Calculate phi
# phi = (p - 1) * (q - 1)

# # Choose public key
# e = 2
# while e < phi:
#     if gcd(e, phi) == 1:
#         break
#     e += 1

# # Find private key
# d = mod_inverse(e, phi)

# # Original message
# msg = 7

# # Encrypt message
# encrypted = (msg ** e) % n

# # Decrypt message
# decrypted = (encrypted ** d) % n

# # Output
# print("Without Library RSA")
# print("Public Key:", (e, n))
# print("Private Key:", (d, n))
# print("Original Message:", msg)
# print("Encrypted Message:", encrypted)
# print("Decrypted Message:", decrypted)
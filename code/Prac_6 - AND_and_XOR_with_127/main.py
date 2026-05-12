text = "Hello World"

print("Original String:", text)

print("\nAND Operation with 127:")
for ch in text:
    print(chr(ord(ch) & 127), end="")

print("\n\nXOR Operation with 127 (ASCII values):")
for ch in text:
    print(ord(ch) ^ 127, end=" ")









































# Definition

# This program performs bitwise AND and bitwise XOR operations on each character of a string using the value 127.

# Working
# ord() converts character to ASCII value.
# AND (&) operation with 127 keeps ASCII characters mostly unchanged.
# XOR (^) operation with 127 changes character bits and produces transformed output.
# chr() converts ASCII value back to character.

# Example

# For character H
# ASCII:

# 72

# AND:

# 72 & 127 = 72

# XOR:

# 72 ^ 127 = 55

# Character:

# 55 = '7'
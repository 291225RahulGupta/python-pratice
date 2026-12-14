# int - Whole numbers

""" Any Size: python integers never overflow (unlike int32/int64 in C or Numpy)."""
""" Literals: 42, -7, 1_000_000, binary (0b1010), octal (0o17), hex (0xFF)."""
""" Use for counts: epochs, batch size, numbers of layers, indices, random seeds."""

big = 2 ** 100
print(big)
print(0b1010, 0o17, 0xFF, 1_000)
print(bin(10), oct(15), hex(255))
print(int("1010", 2), int("ff", 16))
print(type(5), (5).bit_count())           # bit_length() : count total length, bit_count() : count total 1's


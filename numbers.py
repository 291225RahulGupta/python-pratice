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


# float - decimal numbers

""" 64-bit IEEE-754 "double": about 15-17 significant decimal digits."""
""" Literals: 3.14, .5, 5., 1e-3(=0.001), 6.02e23, -2.5E4"""
""" Use for learning rates, losses, weights, probabilities,metrics."""
""" Floats are approximations in binary, so some decimals are stored with tiny errors."""

import math
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(math.isclose(0.1 + 0.2, 0.3))
print(abs((0.1 + 0.2) - 0.3) < 1e-9)
print(1e-3, 6.02e23, 2.5E4)
print(10 / 3)

""" Never test floats with ==. Use math.isclose(a,b) or abs(a-b) < tolerance. 
The same rule applies to comparing losses, probabilities and metrics in ML code."""

# Special float values: inf and nan
import math
inf = float("inf")
nan = float("nan")
print(inf, -inf, inf > 10**100)
print(nan == nan, math.isnan(nan), nan > 1, nan < 1)
print(inf - inf, 0*inf)
print(math.isinf(inf), math.isfinite(3.0))

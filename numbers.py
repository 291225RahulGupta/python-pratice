import sys
from pathlib import Path

script_dir = Path(__file__).resolve().parent

sys.path = [
    p for p in sys.path
    if Path(p or ".").resolve() != script_dir
]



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


# Arithmetic operators on numbers
print(7 / 2, 7 // 2, 7 % 2, 2 ** 10)
print(-7 // 2, -7 % 2)     # floor division goes DOWN: -3.5 -> -4 (towards the -inf)
print(7.5 // 2, 7.5 % 2)   # works on floats too
print(divmod(17,5))        # (quotient, remainder) together (a // b, a % b) (17/5 = 3 remainder 2 ((quotient=3,remainder=2)))
print(10 / 5, type(10 / 5)) # / ALWAYS returns a float
print(2 ** -1, 4 ** 0.5)
print(abs(-3.2), pow(2, 5), pow(2, 5, 7)) # pow with 3 args = modular power (pow(base,exponent,modulus))  (32 mod 7 = 4)

""" Rule: int op int gives int (except /), anything involving a float gives float. """
print(type(3 + 4), type(3 + 0.4), type(3 * 1.0))
print(type(6 / 3), type(6 // 3), type(2 ** 3), type(2 ** -3))


# Rounding and the math module
import math
print(round(3.14159, 2), round(2.5), round(3.5), round(-2.5), round(-3.5))     # banker's rounding: .5 -> even
print(math.floor(3.7), math.ceil(3.2), math.trunc(-3.7), int(-3.7))
print(math.sqrt(16), math.pi, math.e)
print(math.exp(1), math.log(math.e), math.log10(1000), math.log2(8), math.log(8,2))    # log((number,base))
print(math.factorial(5), math.comb(5,2), math.prod([1, 2, 3, 4]), math.isqrt(17))   # isqrt retruns the integer part
print(math.sin(math.pi/2), math.cos(0), math.degrees(math.pi))
print(max(3, 9, 4), min(3, 9, 4), sum([1, 2, 3]))


# Numeric limits and overflow of floats

import math, sys
print(sys.float_info.max)
print(sys.float_info.epsilon)
print(len(str(10 ** 400)))     # int: no problem (a 401-digit number)
try:
    print(math.exp(1000))      # float function: overflow error
except OverflowError as e:
    print("OverflowError:", e)
print(1e308 * 10)              # float arithmetic overflow gives inf (no error)

# bool is a number too

print(True + True, True * 10, False + 5)
print(isinstance(True, int))
preds_correct = [True, False, True, True]
print(sum(preds_correct), sum(preds_correct) / len(preds_correct))    # counts and accuracy


# complex, Decimal and fraction (brief)

from decimal import Decimal
from fractions import Fraction
print(3 + 4j, abs(3 + 4j))      # complex numbers (used in signal processing / FFT)
print(Decimal("0.1") + Decimal("0.2"))   # exact decimal arithmetic (money)
print(Fraction(1, 3) + Fraction(1, 6))   # exact rational arithmetic 


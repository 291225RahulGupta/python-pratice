learning_rate = 0.01
epochs = 20
model_name = "linear"
use_gpu = False
print(learning_rate, epochs, model_name, use_gpu)
print(type(learning_rate), type(epochs), type(model_name), type(use_gpu))

# Dynamic typing : the same name can later point to different type.

x = 10
print(x, type(x))
x = "ten"
print(x, type(x))
x = x + "!"
print(x)

# Re-assignment uses the old value: the right side is evaluted first, then the name is rebound.

step = 1
step = step + 1    # right side uses old value 1, so step becomes 2
step += 1          # shorthand for step = step + 1
print(step)

# Reserved words include (keywords) 
import keyword
print(keyword.iskeyword("class"), keyword.iskeyword("print"), keyword.iskeyword("match"))
print(keyword.iskeyword("match"), keyword.issoftkeyword("match"), keyword.iskeyword("case"), keyword.issoftkeyword("case'"))
print(keyword.kwlist[:35])

# Multiple assignment, swapping , unpacking

a, b , c = 1, 2, 3      # tuple unpacking (any value go in any variable)
x = y = z = 0           # same value to serval names
a, b = b, a             # swap without a temporary variable
print(a, b, c, x, y, z)
first, *middle, last = [10, 20, 30, 40, 50]   # star collects the rest
print(first, middle, last)
height, width = (480, 640)
print(height * width)


# Names are references: identity and aliasing
# Assignment never copies a mutable object; it just adds another name. This is the source of many ML bugs (e.g. modifying X also changes your "backup")

a = [1, 2, 3]
b = a          # b is another name for the SAME list
b.append(4)
print(a)
c = a.copy()   # a real (shallow) copy
c.append(5)
print(a, c)
print(a is b, a is c, a == c)
n = 5
m_ = n
n = n + 1
print(n, m_)     # numbers are immutable: m_ is unaffected


# Comments, docstrings, indentation, line continuation

# This is a commit: python ignores it 
lr = 0.1   # inline commit explaining the value
"""A string on its own line acts as a multi-line commit / docstring."""

total = (1 + 2 +
         3 + 4)      # parentheses allow a statement to span lines
print(total)

if total > 5:
    print("big")         # 4 spaces of indentation define the block
    print("still inside the if")
print("outside the if")


# Deleting names, scope and common errors
temp = 99
del(temp)      # removes the name
print(temp)   # NameError: name 'temp' is not defined

"""Scope: a name created at the top level of a file is global. Names created inside a function exist 
only there. for this guide all variables are global; keep that in mind when you later write functions"""


# A hyper-parameter block
"""In ML scripts you usually collect settings at the top, with UPPER_CASE names and digit separators 
for readability"""

SEED = 42
LEARNING_RATE = 1e-3    # scientific notation = 0.001
BATCH_SIZE = 32
EPOCHS = 10
NUM_SAMPLES = 1_000_000   # underscores are ignored: easier to read
OPTIMIZER = "adam"
SHUFFLE = True
MAX_DEPTH = None        # None = "no limit / not set"
print(LEARNING_RATE, NUM_SAMPLES, MAX_DEPTH)


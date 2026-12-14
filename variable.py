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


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
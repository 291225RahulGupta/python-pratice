# Creatings strings

a = 'single quotes'
b = "double quotes"
c = "It's esay"      # use the other quote type inside
d = """triple quotes
span several lines"""
e = ''               # empty string
print(a, b, c, sep=" | ")
print(d)
print(len(e), len(b))     # len(b) also counts space 
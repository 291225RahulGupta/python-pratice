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

# Escape sequences and raw strings

print("line1\nline2")
print("a\tb")
print("C:\\data\\train.csv")
print(r"C:\data\new_folder")     # raw string: \n stays as two characters
print("caf\u00e9")

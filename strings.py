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

# Indexing and slicing

s = "machine"
print(s[0], s[-1], s[1:4], s[:3], s[3:], s[::2], s[::-1])
print(s[10:20] == "")     # slices never raise errors when out of range
try:
    print(s[10])          # a single bad index does
except IndexError as e:
    print("IndexError:", e)

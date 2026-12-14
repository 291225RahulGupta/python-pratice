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

# Immutability, concatenation, repetition, membership

s = "deep"
try:
    s[0] = "D"
except TypeError as e:
    print("TypeError:", e)
s = "D" + s[1:]      # build a NEW string instead
print(s)
print("ab" + "cd", "ab" * 3, "-" * 20)
print("eep" in "deep", "x" not in "deep", len("deep"))
print("apple" < "banana", "Zebra" < "apple", "10" < "9")    # compared character by character


# The most useful string methods
""" Methods return NEW strings; they never change the original. """

text = " Machine Learning is FUN, really fun "
print(text.lower())                   # all characters are in lowercase
print(text.upper())                   # all characters are in uppercase
print(text.title())                   # words of first character is only uppercase and remaining in lower case
print(text.strip())                   # remove surrounding whitespace both sides
print(text.lstrip())                  # remove surrounding whitespace left side
print(text.rstrip())                  # remove surrounding whitespace right side
print(text.split())                   # s.split(sep)   cut into a list given sep, if not given then split on any whitespace
print("-".join(["1", "2", "3"]))      # sep.join(list)  glue a list of strings, if sep not given then output(123)
print(text.replace("rea","R"))        # s.replace(old,new) replace all occurences
print(text.find("FUN"))               # position (find gives -1 if missing; index raises)
print(text.index("FUN"))              # find,index give only first occurunce index number
print(text.count("ea"))               # how many times
print(text.startswith(" Mac"))        # test prefix
print(text.endswith(" "))             # test suffix
print(text.isdigit())                 # charcters class texts (digits present)
print(text.isalpha())                 # charcters class texts (alphabet present)               
print(text.isalnum())                 # charcters class texts (both present)
print(text.splitlines())              # split into lines
print(text.encode())                  # text <-> bytes file and network IO
print("7".zfill(6))                   # padding output(000007)
print("17".center(6))                 # padding output(   17  )


clean = text.strip().lower()
print(clean)
print(clean.split())                  # no argument: split on any whitespace
print(clean.replace("fun","great"))
print(clean.count("fun"), clean.find("learning"), clean.startswith("machine"))
words = ["a", "b", "c"]
print(" - ".join(words), ",".join(words))
print("7".zfill(3), "ml".center(10, "*"), "42".isdigit(), "4.2".isdigit())
print(ord("A"), chr(66), "abc" < "abd")

# Iterating over a string

for ch in "ML":
    print(ch, ord(ch))
vowels = 0
for ch in "machine learning":
    if ch in "aeiou":
        vowels += 1
print("vowels:",vowels)

# ML example: tiny text preprocessing
review = " I LOVED this movie!!! Best film, ever. "
lowered = review.lower().strip()
no_punct = ""
for ch in lowered:
    if ch.isalnum() or ch == " ":      # keeps letters, digits, spaces
        no_punct += ch 
tokens = no_punct.split()
print(tokens)
print(len(tokens), "tokens;", len(set(tokens)), "unique") 
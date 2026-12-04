text = input()
words = text.split()
abbr = ""

for word in words:
    if len(word) >= 3:
        abbr += word[0].upper()

print(abbr)

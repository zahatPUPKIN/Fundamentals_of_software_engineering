import re
text = input()
sentenses = re.split(r'(?<=[.?!])\s+', text.strip())
for i in sentenses:
    print(i)
print(f'Количество предложений {len(sentenses)}')
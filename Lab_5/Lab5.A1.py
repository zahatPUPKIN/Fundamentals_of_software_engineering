def forma(text):
    while '(' in text and ')' in text:
        left = text.rfind('(')
        right = text.find(')', left)
        text = text.replace(text[left:right+1], '')
    return text.split()


a = input('Введите текст: ')
result = forma(a)
for i in result:
    print(i, '', end = '')
    

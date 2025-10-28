camel_case = input("Saisissez un nom de variable en camelCase : ")

snake_case = ""
for i, char in enumerate(camel_case):
    if char.isupper() and i != 0:
        snake_case += "_" + char.lower()
    else:
        snake_case += char.lower()

print(snake_case)

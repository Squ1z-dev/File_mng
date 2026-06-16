message = input("Введіть коротке повідомлення: ")

file = open("message.txt", "w")
file.write(message)
file.close()

file = open("message.txt", "r")
content = file.read()
file.close()

print(content)
print("Повідомлення збережено у файл message.txt")

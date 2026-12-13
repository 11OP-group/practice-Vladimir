server_a  = set(input("Введите имена файлов в a: ").split())
server_b = set(input("Введите имена файлов в b: ").split())

c = server_a&(server_b)

print("Общие данные: ", c)
print("Потерянные: ", server_a - server_b)
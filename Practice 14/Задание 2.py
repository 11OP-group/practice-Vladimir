id = set(input("Введите разрешенные ID: ").split())

new_id = input("Введите новые ID: ").split()

for i in new_id:
    if i not in id:
        id.add(i)
        print("added")
    else:
        print("OK")
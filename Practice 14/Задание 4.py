CRU = set (input("Введите имена: ").split())
MI_6 = set(input("Введите имена: ").split())
KGB = set(input("Введите имена: ").split())

print((CRU & MI_6) - KGB)
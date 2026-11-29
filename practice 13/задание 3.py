adres = "C:\Windows\System32\calc.exe"

#тут мы короче разделяем элементы адреса
razdel = adres.split('\\')
print(razdel)

#тут мы короче выводим все элементы адреса на отдельной строке
for s in razdel:
    print(s)


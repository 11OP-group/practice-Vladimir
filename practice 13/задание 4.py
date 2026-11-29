ip_adres = input("Введите корректный IP адрес: ").split('.')

if len(ip_adres) == 4 and 0 <= int(ip_adres[0]) <= 255 and 0 <= int(ip_adres[1]) <= 255 and 0 <= int(ip_adres[2]) <= 255 and 0 <= int(ip_adres[3]) <= 255:
    print("Да")

else:
    print("Нет")


number = int(input(" Введите кол - во строк: "))

spisok = []

for i in range(number):
    strok =  input("Введите число: ")
    spisok.extend(strok)

print(spisok)

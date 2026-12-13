all_sotr = set(range(11))

id_one = set (map(int,input("Введите id сотрудников из 1-го отдела:").split()))
id_two = set (map(int, input("Введите id сотрудников из 2-го отдела:").split()))
id_three = set (map(int, input("Введите id сотрудников из 3-го отдела:").split()))

none_id = all_sotr - (id_one | id_two | id_three)

print(none_id)
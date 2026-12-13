IP_1 = set(input("Введите первый ip дрес: ").split())
IP_2 = set(input("Введите второй ip дрес: ").split())
IP_3 = set(input("Введите третий ip дрес: ").split())

all_ip = IP_1 | IP_2 | IP_3

ip_all = IP_1 & IP_2 & IP_3

vse = all_ip - ip_all

print(*sorted(vse))
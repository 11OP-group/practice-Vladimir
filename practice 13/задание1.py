numbers = [2, 6, 3, 14, 10, 4, 11, 16, 12, 5, 4, 16, 1, 0, 8, 16, 10, 10, 8, 5, 1, 11, 10, 10, 12, 0, 0, 6, 14, 8, 2, 12, 14, 5, 6, 12, 1, 2, 10, 14, 9, 1, 15, 1, 2, 14, 16, 6, 7, 5]

print("длинна списка равна: ", len(numbers))

print("Последний элемент списка: ", numbers[-1])

print("список в обратном порядке: ", numbers.reverse(), numbers)

if "17" in numbers and "5" in numbers:
    print("Yes")
else:
    print("No")

del_numbers = numbers.pop(0), numbers.pop(48)

print(del_numbers)
print(numbers)

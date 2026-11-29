numbers = [8, 9, 10, 11]

numbers[1] = 17
print(numbers)

numbers.append(4)
numbers.append(5)
numbers.append(6)
print(numbers)

del numbers[0]
print(numbers)

numbers.extend(numbers)
print(numbers)

numbers.insert(2,25)
print(numbers)

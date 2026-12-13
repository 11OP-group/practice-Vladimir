word = input("Введите слова: ").split()
words = []

for i in word:
    if i not in words:
        words.append(i)
words.sort()

sorted_words = sorted(words)

print(words)
print("кол - во слов: ", len(words))
print(sorted_words)
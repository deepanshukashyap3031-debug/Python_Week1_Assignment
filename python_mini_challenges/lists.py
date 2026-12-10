# Challenge 3: Sort a List Without Using sort()

numbers = [8, 3, 6, 1, 9, 2]

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] > numbers[j]:
            numbers[i], numbers[j] = numbers[j], numbers[i]

print("Original List: [8, 3, 6, 1, 9, 2]")
print("Sorted List:", numbers)
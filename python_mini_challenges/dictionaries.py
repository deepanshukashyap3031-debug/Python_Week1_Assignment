# Challenge 1: Count Character Frequency

text = "banana"

frequency = {}

for char in text:
    frequency[char] = frequency.get(char, 0) + 1

print("Original Text:", text)
print("Character Frequency:")

for char, count in frequency.items():
    print(char, ":", count)
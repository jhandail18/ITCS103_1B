total = 0

word = input("Enter a word: ")
word_length = len(word)
numbers = []

for i in range(word_length):
    num = eval(input(f"Enter number {i + 1}:"))
    numbers.append(num)
    total += num
    
average = total / word_length
    
print(f"{numbers}")
print(f"The length of the word is {word_length}")
print(f"The average of the numbers is {average}")
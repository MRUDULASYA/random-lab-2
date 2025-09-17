import random
subset = input("Enter the subset of digits/alphabets to use: ")
length = int(input("Enter the length of random string: "))
random_string = ""
for i in range(length):
    char = random.choice(subset)
    random_string = random_string + char
print("Random string:", random_string)

# Predictions for part 1:
# Snippet 1: This will throw a TypeError because it is trying to concatenate a str and an int.
# print("The answer is: " + 42)
# Snippet 2: This will throw a TypeError because the input is never converted into an int before attempting to apply math to it.
# favorite = input("Favorite number: ")
# result = favorite + 10
# print(result)
# Snippet 3: This will throw a SyntaxError because the second quotation mark is missing.
# print("Hello World)
# Snippet 4: This will throw a ValueError because when you specify int it will be expecting a whole number, not text.
# age = int("twenty-five")
# Snippet 5: This will throw a NameError because username is called but never defined.
# print(username)

# Crash-Proof Number Collector
try:
    num1 = int(input("Enter a whole number: "))
    if num1 < 0:
        print("Please enter only positive, whole numbers. Using 0 instead.")
        num1 = 0
except ValueError:
    print("That is not a valid number. Using 0 instead")
    num1 = 0

try:
    num2 = int(input("Enter a second, whole number: "))
    if num2 < 0:
        print("Please enter only positive, whole numbers. Using 0 instead.")
        num2 = 0
except ValueError:
    print("That is not a valid number. Using 0 instead")
    num2 = 0

try:
    num3 = int(input("Enter a third, whole number: "))
    if num3 < 0:
        print("Please enter only positive, whole numbers. Using 0 instead.")
        num3 = 0
except ValueError:
    print("That is not a valid number. Using 0 instead")
    num3 = 0

sum = num1 + num2 + num3
average = sum / 3

print(f"Your numbers: {num1}, {num2}, {num3}")
print(f"Sum: {sum}")
print(f"Average: {average:.2f}")

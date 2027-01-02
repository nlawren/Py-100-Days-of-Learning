# Day 13 - Debugging
# Coding Exercise 12 - Debugging odd or even


def odd_or_even(number):
    if number % 2 == 0:
        return "This is an even number."
    else:
        return "This is an odd number."


number = float(input("Enter a number: "))
answer = odd_or_even(number)
print(f"The result is {answer}")

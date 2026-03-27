''''Develop a Python program to check whether a given number is palindrome or not and count the number of occurrences of each digit in the input number. '''


num = input("Enter a number: ")

# Palindrome check
rev = num[::-1]

if num == rev:
    print("Palindrome")
else:
    print("Not a Palindrome")

# Count digit occurrences (simple logic)
print("Digit occurrences:")
for digit in set(num):
    print(digit, ":", num.count(digit))


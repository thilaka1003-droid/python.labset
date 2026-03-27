'''Develop a python program to compute the gcd of two given numbers using function with argument and return value. '''


def find_gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


# Take input
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Call function
gcd = find_gcd(num1, num2)

# Display result
print("GCD is:", gcd)
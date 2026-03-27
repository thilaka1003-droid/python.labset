'''Defined as a function F as Fn = Fn-1 + Fn-2. Write a Python program which accepts a value for N (where N >0) as input and pass this value to the function. Display suitable error message if the condition for input value is not followed. The first two terms are 0 and 1 A Fibonacci sequence is the integer sequence of 0, 1, 1, 2, 3, 5, 8.... '''


def fibonacci(n):
    a = 0
    b = 1

    print("Fibonacci sequence:")
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b


# Take input
n = int(input("Enter a positive number: "))

# Check condition
if n > 0:
    fibonacci(n)
else:
    print("Error: Please enter a value greater than 0")
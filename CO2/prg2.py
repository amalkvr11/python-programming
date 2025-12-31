def fibonacci(n):
    a, b = 0, 1
    for i in range(n):
        print(a, end=' ')
        a, b = b, a + b

# Get input from the user
num = int(input("Enter how many Fibonacci numbers to generate: "))
fibonacci(num)
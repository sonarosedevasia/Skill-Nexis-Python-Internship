# Even/Odd and Prime Number Checker

def is_prime(num):
    if num <= 1:
        return False

    for i in range(2, num):
        if num % i == 0:
            return False

    return True


num = int(input("Enter a number: "))

# Check even or odd
if num % 2 == 0:
    print(num, "is an even number")
else:
    print(num, "is an odd number")

# Check prime or not
if is_prime(num):
    print(num, "is a prime number")
else:
    print(num, "is not a prime number")
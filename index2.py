def sum_of_squares(n):
    total = 0
    for i in range(1, n + 1):
        total += i * i
    return total
n = int(input("Enter a number: "))

print("Sum of squares of first", n, "natural numbers is", sum_of_squares(n))
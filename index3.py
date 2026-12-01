def average():
    n = int(input("Enter the number of values: "))
    
    total = 0
    for i in range(n):
        num = float(input(f"Enter number {i + 1}: "))
        total += num
    
    return total / n

avg = average()
print("Average =", avg)
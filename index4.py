n = int(input("Enter the value of n: "))

previous = 0

for i in range(1, n + 1):
    sum = i + previous
    print("Current Number:", i, "Previous Number:", previous, "Sum:", sum)
    previous = i
limit = int(input("Enter the limit: "))

for num in range(1, limit + 1):
    digits = len(str(num))
    total = 0
    temp = num
    while temp > 0:
        total += (temp % 10) ** digits
        temp //= 10
    if total == num:
        print(num, end=" ")
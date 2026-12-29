nums = list(map(int, input("Enter numbers: ").split()))
first = second = None

for n in nums:
    if first is None or n > first:
        first, second = n, first
    elif n != first and (second is None or n > second):
        second = n

print("Second largest:", second if second is not None else "Not found")
num = int(input("Enter a number: "))
digits = str(num)
power = len(digits)
total = sum(int(d) ** power for d in digits)
if total == num:
    print(f"{num} is an Armstrong number.")
else:
    print(f"{num} is not an Armstrong number.")

def is_multiple(a:int,b:int) -> bool:
    if a % b == 0 or b % a == 0:
        return True
    else:
        return False

a = int(input("Enter your first number: "))
b = int(input("Enter your second number: "))
print(is_multiple(a,b))

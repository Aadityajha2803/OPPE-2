def starts_and_ends_with_same_vowels(s: str) -> bool:
    a = "AEIOUaeiou"
    b = s.lower()
    if b[0] in a and b[-1] in a:
        if b[0] == b[-1]:
            return True
        return False
    else:
        return False

s = input()
print(starts_and_ends_with_same_vowels(s))
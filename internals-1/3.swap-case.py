def swap_case(s):
    return s.swapcase()

s = input().strip()
result = swap_case(s)
print(result)


def swap_case(s):
    result = ""
    for char in s:
        if char.isupper():
            result += char.lower()
        elif char.islower():
            result += char.upper()
        else:
            result += char  # Keep spaces, digits, symbols unchanged
    return result

s = input().strip()
result = swap_case(s)
print(result)
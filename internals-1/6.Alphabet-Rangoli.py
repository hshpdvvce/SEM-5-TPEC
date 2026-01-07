def print_rangoli(n):
    import string
    
    alpha = string.ascii_lowercase

    width = 4 * n - 3

    for i in range(n):
        left_part = alpha[n-1: n-1-i: -1] + alpha[n-1-i:n]
        line = '-'.join(left_part)
        print(line.center(width, '-'))

    for i in range(n - 2, -1, -1):
        left_part = alpha[n-1: n-1-i: -1] + alpha[n-1-i:n]
        line = '-'.join(left_part)
        print(line.center(width, '-'))

n = int(input())
print_rangoli(n)  
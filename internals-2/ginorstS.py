def sort_string(s):
 return ''.join(sorted(s, key=lambda ch: (
 0 if ch.islower() else
 1 if ch.isupper() else
 2 if ch.isdigit() and int(ch) % 2 == 1 else
 3, ch)))

s = input()
print(sort_string(s))
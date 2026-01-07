S = input("Enter a string: ")
count = 1
result = []
for i in range(1, len(S)):
 if S[i] == S[i - 1]:
    count += 1
 else:
    result.append((count, S[i - 1]))
    count = 1
result.append((count, S[-1]))
print(*result)
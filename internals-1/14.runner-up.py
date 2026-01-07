n = int(input().strip())
arr = list(map(int, input().split()))

# Get distinct scores, sort them and pick the second-highest
distinct = sorted(set(arr))
print(distinct[-2])
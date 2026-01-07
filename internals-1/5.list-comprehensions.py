# These are the inputs
x = int(input())
y = int(input())
z = int(input())
n = int(input())

# Create an empty list to store the results
result = []

# The first loop for 'i'
for i in range(x + 1):
    # The second loop for 'j'
    for j in range(y + 1):
        # The third loop for 'k'
        for k in range(z + 1):
            # The conditional check
            if (i + j + k) != n:
                # If the sum is not 'n', add the coordinate to the list
                result.append([i, j, k])

print(result)
print(len(result))







# x = int(input())
# y = int(input())
# z = int(input())
# n = int(input())
    
#     # Using list comprehension to generate all possible [i, j, k] such that sum != n
# result = [[i, j, k] 
#               for i in range(x + 1) 
#               for j in range(y + 1) 
#               for k in range(z + 1) 
#               if (i + j + k) != n]
    
# print(result)
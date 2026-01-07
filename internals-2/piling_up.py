from collections import deque

for _ in range(int(input())):
    input()  # Skip the number of cubes (not needed)
    d = deque(map(int, input().split()))
    top = 10**18  # Start with a very large number
    ok = "Yes"
    
    while d:
        # Take the larger cube from either end
        x = d.popleft() if d[0] >= d[-1] else d.pop()
        
        if x <= top:
            top = x  # This cube can be placed (it's smaller than the current top)
        else:
            ok = "No"  # Can't place this cube (it's larger than current top)
            break
    
    print(ok)
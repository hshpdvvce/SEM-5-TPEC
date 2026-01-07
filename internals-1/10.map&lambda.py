cube = lambda x: x**3

l=[]
def fib(n):
    a,b=0,1
    for _ in range(n):
        l.append(a)
        a,b=b,a+b
    return l    

n = int(input())
print(list(map(cube,fib(n))))
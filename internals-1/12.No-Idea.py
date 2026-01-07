arr=list(map(int,input().split()))
A=set(map(int,input().split()))
B=set(map(int,input().split()))

happy=0
for x in arr:
    if x in A:
        happy+=1
    if x in B:
        happy-=1
print(happy)
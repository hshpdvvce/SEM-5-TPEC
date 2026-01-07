import os
from datetime import datetime

l=[]
def time_delta(t1, t2):
    format = '%a %d %b %Y %H:%M:%S %z'
    dt1 = datetime.strptime(t1, format)
    dt2 = datetime.strptime(t2, format)
    delta = abs(dt1 - dt2)
    return int(delta.total_seconds())

t = int(input())
for t_itr in range(t):
    t1 = input()
    t2 = input()
    delta = time_delta(t1, t2)
    l.append(delta)

print(*l, sep="\n")
r=int(input())
c=int(input())
l=[]
for i in range(r):
    v=list(map(int,input().split()))[:c]
    l.append(v)
print(l)

for i in range(len(l)):
    for j in range(len(l)-i-1):
        if sum(l[j])>sum(l[j+1]):
            l[j],l[j+1]=l[j+1],l[j]
print(l)
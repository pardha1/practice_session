#QUETION_1:
#INPUT:1 2 3 4 5 65 6 76 7
#N=2
#OUTPUT:((1, 2), (3, 4), (5, 65), (6, 76), (7,))
'''
t=tuple(map(int,input().split()))
n=int(input())
res=[]
for i in range(0,len(t),n):
    res.append(tuple(t[i:i+n]))
print(tuple(res))'''

#second least element:
x=tuple(map(int,input().split()))
lst=list(x)
for i in range(len(lst)):
    for j in range(i+1,len(lst)):
        if lst[i]>lst[j]:
            lst[i],lst[j]=lst[j],lst[i]
great=lst[i]
for i in range(1,len(lst)):
    if i>great:
        print(lst[i])
        break


    




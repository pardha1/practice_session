#DAY_1:
#QUESTION_1:
#CUMMULATION FREQUENCY:
'''
n=int(input())
l=[]
for i in range(n):
    n=int(input())
    l.append(i)
print(l)
s=[]
for j in range(len(l)):
    if j==0:
        s.append(j)
    else:
        t=s[j-1]+l[j]
        s.append(t)
print(s)
'''

#QUESTON_2:
#[1, 2, 3, 4, 5]
#[[1, 2], [2, 3], [3, 4], [4, 5]]
'''
n=int(input())
l=[]
for i in range(n):
    v=int(input())
    l.append(v)
print(l)
r=[]
for i in range(len(l)-1):
    r.append([l[i],l[i+1]])
print(r)
'''

#Question_3:
#list comprehension:
'''
rows=int(input())
col=int(input())
l=[]
for i in range(rows):
    v=list(map(int,input().split()))[:col]
    l.append(v)
print(l)
s=0
f=[]
for i in range(col):
    for j in range(rows):
        s+=l[j][i]
        f.append(s)
    print(s)
'''   
    
  
#combinations:
n=int(input())
l=[]
for i in range(n):
    v=int(input())
    l.append(v)
print(l)




    
        

    
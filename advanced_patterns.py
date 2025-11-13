'''
n = 5
a = [[' ']*n for _ in range(n)]    
num = 1
print(a)

#---- Top row (left → right)
for i in range(n):
    a[0][i] = num
    num += 1

# ---- Right column (top → bottom)
for i in range(1, n):
    a[i][n-1] = num
    num += 1

# ---- Bottom row (right → left)
for i in range(n-2, -1, -1):
    a[n-1][i] = num
    num += 1

# ---- Left column (bottom → top)
for i in range(n-2, 0, -1):
    a[i][0] = num
    num += 1
    
    
for i in range(1,n-1):
    a[1][i]=num
    num+=1

for i in range(2,n-2):
    a[i][n-2]=num
    num+=1
    
for i in range(3,0,-1):
    a[3][i]=num
    num+=1
    
for i in range(1,3):
    a[2][i]=num
    num+=1

# ---- Print
for row in a:
    for x in row:
        print(f"{x:2}", end=" ")
    print()
'''





#column-pattern:
'''
 1  6 11 16 21 
 2  7 12 17 22 
 3  8 13 18 23 
 4  9 14 19 24 
 5 10 15 20 25 '''

'''
n=5
a=[[" "]*5 for i in range(n)]
num=1
for i in range(n):
    for j in range(n):
        a[j][i]=num
        num+=1
    print(a)
    
for i in a:
    for j in i:
        print(f"{j:2}",end=" ")
    print()
'''
 
#snake pattern:
'''    
 1 10 11 20 21 
 2  9 12 19 22 
 3  8 13 18 23 
 4  7 14 17 24 
 5  6 15 16 25 '''

'''
n=5
a=[[" "]*n for i in range(n)]
num=1

for i in range(n):
    if i%2==0:
        for j in range(n):
            a[j][i]=num
            num+=1
    else:
        for k in range(n-1,-1,-1):
            a[k][i]=num
            num+=1
for i in a:
    for j in i:
        print(f"{j:2}",end=" ")
    print()
'''
  
'''
 1  2  3  4
  8  7  6  5
  9 10 11 12
 16 15 14 13
'''

'''
n=4
a=[[" "]*n for i in range(n)]
print(a)
num=1

for i in range(n):
    if i%2==0:
        for j in range(n):
            a[i][j]=num
            num+=1
    else:
        for j in range(n-1,-1,-1):
            a[i][j]=num
            num+=1
        print(a)
for i in a:
    for j in i:
        print(f"{j:3}",end="")
    print()
'''            

n=int(input())
a=[[" "]*(n+2) for i in range(n+1)]
print(a)
num=1

for i in range(n+1):
    a[i][0]=num
    num+=1
print(a)

for i in range(1,6):
    a[4][i]=num
    num+=1
print(a)

for i in range(n-1,-1,-1):
    a[i][n+1]=num
    num+=1
print(a)

for i in range(n,0,-1):
    a[0][i]=num
    num+=1
print(a)


for i in range(1,n):
    a[i][1]=num
    num+=1
print(a)

for i in range(2,n+1):
    a[n-1][i]=num
    num+=1
print(a)

for i in range(2,0,-1):
    a[i][n]=num
    num+=1
print(a)

for i in range(3,1,-1):
    a[1][i]=num
    num+=1
print(a)

for i in range(2,n):
    a[2][i]=num
    num+=1
print(a)


for i in a:
    for j in i:
        print(f"{j:2}",end=" ")
    print()
    
    








                    
                

            
                
                











'''
     *
    ***
   *****
  *******
 *********'''
'''n=int(input())
for i in range(n):
    for j in range(n-i):
        print(" ",end="")
    for k in range(2*i+1):
        print("*",end="")
    print()'''




'''
    **
   ****
  ******
 ********
**********
'''
'''
n=int(input())
for i in range(n):
    for j in range(n-i-1):
        print(" ",end="")
    for k in range(i+1):
        print("*",end="")
    for k in range(i+1):
        print("*",end="")
    print()
'''

#
n=4
for i in range(n):
    for j in range(n+3):
        if j==n-i-1 or i+3==j or i==n-1:
            print("*",end="")
        else:
            print(" ",end="")
    print()
            

    


Set1 = input().split()
Set1 = set(Set1)
di = {}
for i in Set1:
    if len(i) in di.keys():
        L1= di[len(i)]
        L1.append(i)
    else:
        
        di[len(i)] =[i]
print(di)



    


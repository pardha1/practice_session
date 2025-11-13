#Day-3
#reverse word in a sentence:
#input: python is fun
#output: fun is python
'''
n=input().split()
for i in range(len(n)-1,-1,-1):
    print(n[i],end=" ")
print()
'''

#question:2
#find longest word:
'''
sentence = input().split()
m= 0
for word in sentence:
    if len(word) > m:
        m= len(word)
        
l = []
for word in sentence:
    if len(word) == m:
        l.append(word)

print("Longest words are:", l)
'''
    
    
    
#question:3
#first non repeating character:
'''s= input()
found = False

for ch in s:
    count = 0
    for c in s:
        if c == ch:
            count += 1
    if count == 1:
        print("First non-repeating character:", ch)
        found = True
        break

if not found:
    print("No non-repeating ")
'''

'''
s=input()
d={}
for i in s:
    if i not in d:
        d[i]=1
    else:
        d[i]+=1

for i in d:
    if d[i]==1:
        print(i)
        break
    
'''

    


#Day_4:
#remove all digits from a string:
'''
s=input()
result=""
for i in s:
    if (i.isdigit() or i.isspace()) :
        pass
    else:
        result+=i
print(result)
'''
        

#word count without using split()
'''
s = "j b"
count = 1

for ch in s:
    if ch == ' ':
        count += 1

print("Word count:", count)
'''

#captilize the first letter of each word without title():
'''
s = input().split()
result = ""

for w in s:
    result += w[0].upper() + w[1:] + " " 
print(result)
'''

#Day_5:
#aragange string lowercase should comefirst?
'''
a=input()
s=""
c=""
for i in a:
    if i.islower():
        s+=i
    else:
        c+=i
print(s+c)
'''       


#first from first next last from second?
#using buit-in
#using max:
'''
str1 = "Hello"
str2 = "Python"
result = ""
max_len = max(len(str1), len(str2))

for i in range(max_len):
    if i < len(str1):
        result += str1[i]               
    if i < len(str2):
        result += str2[-(i+1)]          

print("Result:", result)
'''

#without using built-in max
'''
str1 = "Hello"
str2 = "Python"

result = ""
len1 = len(str1)
len2 = len(str2)

for i in range(len1 + len2):
    if i < len1:
        result += str1[i]          
    if i < len2:
        result += str2[-(i+1)]     

print("Result:", result)
'''

#using zip ,reversed
#from itertools import zip_longest
'''
s1 = "Hello"
s2 = "Python"
result = ""

for ch1, ch2 in zip_longest(s1, reversed(s2),fillvalue=""):
    result += ch1 + ch2

print(result)
'''

#3_question:
#Total number of matching charcters in a string:
#x="hard";y="easy"  output: 1
#using set:
'''
string1 = input()
string2 = input()   
match = 0
for i in set(string1): 
    if i in set(string2): 
        match+=1
print(match)
'''


#without set:
'''
x = input()  
y= input()  
match = 0
checked = []  

for char in x:
    if char not in checked and char in y:
        match += 1
        checked.append(char)  

print(match)
'''

#Day_6:
#new str made of the middle of 3 char:
#pythonprogramming --->rog
'''
n=input()
l=len(n)
print(l)
mid=l//2
print(mid)
print(n[mid-1:mid+2])
'''



#quetion_2:
#first and last should capital
'''
n=input().split()
for i in n:
    print(i[0].upper()+i[1:-1]+i[-1].upper())
'''

#question-3:
#append new string in the middle:
#adult,y=kelly---->adkellyult
'''
x=input()
y=input()
l=len(x)
mid=l//2
print(x[:mid]+y+x[mid:])
'''


#Day_6:
#question_1:
#even index to uppercase:
'''
n=input()
s=""
for i in range(len(n)):
    if i%2==0:
        s+=n[i].upper()
    else:
        s+=n[i]
        
print(s)
'''

#question_2:
#first half of the given str in reverse order:
'''
n=input()
l=len(n)
mid=l//2
s=""
for i in range(len(n)):
    if i<mid:
        s=n[i]+s
    else:
        s+=n[i]
print(s)
'''




#question_3
#identify the uncommon words between them:
'''
str1 = input()
str2 = input()
c = {}
for word in str1.split():
    c[word] = c.get(word, 0) + 1
    
for word in str2.split():
    c[word] = c.get(word, 0) + 1
  
uncommonWords =  [i for i in c if c[i] == 1]
print(uncommonWords)
'''

#way_2
'''
str1=input().split()
str2=input().split()
d={}
for i in str1:
    if i not in d:
        d[i]=1
    else:
        d[i]+=1
for i in str2:
    if i not in d:
        d[i]=1
    else:
        d[i]+=1
print(d)
l=[]
for i in d:
    if d[i]==1:
        l.append(i)
        
print(l)
'''

#DAY_7:
#QUESTION_1:
#TWO HALFES OF GIVEN STR IN REVERSE OREDER:
'''
s=input().split()
for name in s:
    mid=len(name)//2
    print(name[:mid][::-1]+name[mid:][::-1],end=" ")
'''

#QUESTION_2:
#PRINT LARGES STR:
'''
n=int(input())
l=input()
print(l[n:]+l[:n])
'''


#QUESTION_3:
#PRINT LARGEST STRING:
'''
x=3
y=input().split()
print(y)
large=y[0]
for i in y:
    if len(i)>len(large):
        large=i
print((len(large),large))
    
'''


#DAY_8:
#QUESTION_1:
#ANAGRAM:
'''
x=input()
y=input()
flag=False
if len(x)==len(y):
    if sorted(x)==sorted(y):
        flag=True
if flag==True:
    print("angram")
else:
    print("not a anagram")
'''

#WAY_2:
'''
x=input().strip()
y=input().strip()
if len(x)==len(y):
    for i in x:
        if i in y:
            x=x.replace(i,"")
            y=y.replace(i,"")
            print(x)
            print(y)
if x==y:
    print("anagram")
else:
    print("not a anagram")
'''
        


#QUESTION_2:
#ARRAGNE IN ALPHABITICAL ORDER:
'''
word = input("Enter a word: ")
letters = list(word)
for i in range(len(letters)):
    for j in range(i + 1, len(letters)):
        if letters[i] > letters[j]:
            letters[i], letters[j] = letters[j], letters[i]

print("Arranged letters:", ''.join(letters))
'''


#QUESTION_3:
#REVERSE WORD IN EVEN INDEX:
'''
x = input().split()
for i in range(len(x)):
    if i % 2 == 0:          
        x[i] = x[i][::-1]   
print(' '.join(x))
'''

#without buit-in:
'''
x = input().split()
print(x)
for i in range(len(x)):
    if i % 2 == 0:     
        word = ""
        for ch in x[i]:
            word = ch + word    
        x[i] = word
print(" ".join(x))
'''

#DAY_9:
#QUESTION_1:
#WORD FREQUENCY:
#a3b3c3
'''
s = input("Enter string: ")
count = 1
result = ""

for i in range(len(s)):
    if i < len(s) - 1 and s[i] == s[i + 1]:
        count += 1
    else:
        result += s[i] + str(count)
        count = 1

print(result)
'''

#QUESTION_2:
#REMOVE COMMON CHAR:
#INPUT:-  X=ABCD -->Y=CDE  OUPPUT:ABE
x=input()
y=input()
a=list(x)
b=list(y)
print(a)
print(b)
l=max(len(a),len(b))
print(l)
for i in range(l):
    if a[i] in b:
        a=a.remove(i)
        b=b.remove(i)
print(a)
print(b)








'''
n=int(input("Enter_number"))
for i in range(1,11):
    print(f"{n} * {i} ={n*i}")
    #print(n,"*",i,"=",n*i)
#gives output table
    
'''
'''
n=int(input("enter num: "))
upto=int(input())
for i in range(1,upto+1):
    print(f"{n} * {i} ={n*i}")
'''

'''
n=int(input("enter num: "))
upto=int(input("Enter End num: "))
for i in range(1,upto+1):

    print(f"{n} * {i} ={n*i}")
    if i%10==0:
        print()
'''

'''
for i in range(65,91):
    print(chr(i),end=" ")
print()
for i in range(97,123):
    print(chr(i),end=" ")
'''
'''
for i in range(ord("A") ,ord("Z")+1):
    print(chr(i),end=" ")
'''

#in While Loop
'''
start=65
while start<91:
    print(chr(start),end=" ")
    start+=1'''
'''
st=90
while st>=65:
    print(chr(st),end=" ")
    st-=1'''


#print capital
'''n="DeVeloPErS"
for i in n:
    if i.isupper():
       print(i,end="")
'''

#print lower
'''n="DeVeloPErS"
for i in n:
    if i.islower():
       print(i,end="")
'''

'''
n="DeVeloPErS"
for i in n:
   if i.isupper():
       print(i.lower(),end="")
   else:
       print(i.upper(),end="")
       
'''
'''
n="DeVeloPErS"
i=0 #travelling through index
while i<len(n):
    if n[i].isupper(): #checkes value present in that index
        print(n[i].lower(),end="")
    else:
        print(n[i].upper(),end="")
    i+=1
'''
'''
n="Coder"
i=len(n)-1 #travelling through index
while i>=0:
    print(n[i],end="")
    i-=1
#reverse
 '''

#Main
'''
a=input("Enter String : ")
temp=a
rev=[]
i=len(temp)-1
while i>=0:
    rev.append(temp[i])
    i-=1
    
final="".join(rev)
if final==a:
    print("Palindrome")
else:
    print("Not Palindrome")
'''

'''
s="codegnan"

count=0
for i in s:
    if i in "aeiouAEIOU":
        count+=1
print("Volwels count : ",count)
    
'''
'''
s="codegnan"
count=0
for i in s:
    if i not in "aeiouAEIOU":
        count+=1
print("Volwels count : ",count)
'''
'''
li=[10,20,30,50,60,1]
s=0
for i in li:
    if i%2==0:
        s= s+ i
print("Total : ",s)

'''
'''
li=[10,20,30,50,60,70]
for i in range(len(li)):
    if i%2==0 and li[i]%2!=0:
        print(li[i])
    '''

li=[10,20,30,50,60,70]
for i in range(len(li)):
    if i%2!=0 and li[i]%2==0:
        print(li[i])
        
 

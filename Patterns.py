'''n=5
for i in range(n,0,-1):
    for j in range(n):
        print(i,end=" ")
    print()
 '''  
'''
n=5
for i in range(n):
    for j in range(n,0,-1):
        print(j,end=" ")
    print()
    '''
'''
for i in range(2):
    for j in range(10,4,-1):
        print(j,end=" ")
    print()'''
'''
for i in range(3):
    for j in range(-1,-4,-1):
        print(j,end=" ")
    print()'''
'''
for i in range(4):
    for j in range(2,9,2):
        print(j,end=" ")
    print()'''
'''
for i in range(6):
    for j in range(10,1,-2):
        print(j,end=" ")
    print()'''

'''
for i in range(3):
    for j in range(3,10,3):
        print(j,end=" ")
    print()'''
'''
for i in range(3,10,3):
    for j in range(3):
        print(i,end=" ")
    print()'''
'''

##Printing Table

n=int(input())
for i in range(1,10+1):
    for j in range(1,5):
        print(f"{j} * {i} = {i*j}",end="    ")
    print()'''

'''
n=int(input())
for i in range(1,10+1):
    for j in range(1,5):
        print(f"{j} * {i} = {i*j}",end="    ")
    print()'''
'''
n=int(input())
for i in range(1,n+1):
    for j in range(1,11):
        print(f"{i} * {j} = {i*j}" ,end ="\n")
    print("\n")'''

#in reverse
'''
n=int(input("Enter start num : "))
p=int(input("Enter end num : "))
for i in range(n,0,-1):
      for j in range(10,0,-1):
          print(f"{i} * {j} = {i*j}")
      print()
      
'''

#prints *
'''
for i in range(4):
    for j in range(i+1):
        print("*",end=" ")
    print()'''
'''
for i in range(6):
    for j in range(i+1):
        print("#",end=" ")
    print()'''

'''
for i in range(6):
    for j in range(i+1):
        print(i,end=" ")
    print()'''

for i in range(4,0,-1):
    for j in range(i):
            print("*",end=" ")
    print()
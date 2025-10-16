'''
# - star pattern
n=5
for i in range(n):
    for j in range(n):
        print("*")



# - Square star pattern
n=5
for i in range(n):
    for j in range(n):
        print("*",end="|")
    print()

 

# - Number pattern
"""
11111
22222
33333
44444
55555
"""
n=5
for i in range(n):
    for j in range(n):
        print(i+1,end=" ")
    print()

# - Number Pattern
"""
12345
12345
12345
12345
12345
"""
n=5
for i in range(n):
    for j in range(n):
        print(j+1,end=" ")
    print()

# - Number pattern 
"""
1 2 3 4
5 6 7 8
9 10 11 12
13 14 15 16
"""
n=4
for i in range(n):
    for j in range(n):
        print(i*n+j+1,end=" ")   
    print()



# - Pattern using ord function
"""
A A A A
B B B B
C C C C
D D D D
"""
n=4
for i in range(n):
    for j in range(n):
        print(ord(value),end=" ")   
    print()



# - Pattern
"""
A B C D
A B C D
A B C D
A B C D
"""
n=5
num = 0
for i in range(n):
    for j in range(n):
        print(chr(65+j),end=" ")
    print()

'''



# - Pattern
"""
A B C D
E F G H
I J K L
M N O P
"""
n=6
num = 0
for i in range(n):
    for j in range(n):
        print(chr(65+num), end=" ")
        num += 1
        if chr(65+num-1)=='Z':
            num=0
    print()

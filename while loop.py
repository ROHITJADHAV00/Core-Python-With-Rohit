#increment byn while loop
print("===================new ========================")
for i in range (1,10):
    for j in range(1,10):
        print(j,end=" ")
    print()
        
print("===================new ========================")

i=1
while i<5:
    j=1
    while j<5:
         print(" * " ,end="  ")
         i+=1
    print()





#using *  pattern while loop using column row change
i=1
while i<=5:
    j=1
    while j<=5:
        if i==2 or j==2: #............ use for row changes  
            print(" # " ,end="  ")
        else:
            print(" * " ,end="  ")
        j+=1
    i+=1
    print()



print("===================new ========================")
#using * while loop using
i=1
while i<=5:
    i+=1
    j=1
    while j<=5:
        print("*", end=" ")
        j+=1
    print()


print("===================new ========================")
#for loop using * operation
for i in range(1,6):
    for j in range(1,6):
        print("*", end="  ")
    print()

print("===================new ========================")

#while using  nested while looop*
i=1
while i<=5:
    print("outer loop=",i)
    i+=1
    j=1
    while j<=5:
        print("inner loop",j)
        j+=1

 
print("===================new ========================")
#de  crement by 1 using while loop
i=50
while i>=1:
    print(i)
    i-=1#.............. decrement by 1
 
#increment by 2 using while loop
i=3
while i<=30:
    print(i)
    i+=3
print("===================new ========================")

#increment by 2 using while loop
i=2
while i<=2:
    print(i)
    i+=2   #...........increment by 2



print("===================new ========================")

#increment by one 2
i=1
while i<=10:
    print(i)
    i+=1#................increment byb 1

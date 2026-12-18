#for looop all example revesion
#  outer for loop i=row
#inner for loop j=column

rows = 5
   


for i in range(rows, 0, -1):

    # Print spaces
    for j in range(rows - i):
        print(" ", end=" ")

    # Print stars
    for k in range(i):
        print("*", end=" ")

    print()
print("==================================")    

# space for left side in trangl down to up :
for i in range(1,6):
    for j in range(6,0,-1): # use for space
        print(end="  ")
    for k in range(6):
        print(end="  ")
    for n in range(1,i):
        print("*",  end=" ")# i assin kela karn1 increment hoil row wise
    print()




print("==================================")    


# space for left side in trangle  top to down :
for i in range(1,6):
    for j in range(1,6): # use for space
        print(end="  ")
    for k in range(1,i):
        print("*",  end=" ")# i assin kela karn1 increment hoil row wise
    print()
print("==================================")    

#draw trangle using for loop
for i in range(1,6):
    for j in range(1,i): # i assin kela karn1 increment hoil row wise 
        print("*",  end=" ")
    print()

print("==================================")    


# use for charachter using assci value 65= A start
for i in range (65,70):
    for  j in range(1,6):
        print(chr(i),end= " ")
    print()
   


print("==================================")    


#use  for multiple pattern r2c2 same =#

for i in range (1,6):
    for  j in range(1,6):
        if i==2 or j==2:
           print("@" , end=" ")
        else:
            print("*" , end=" ")
    print()

print("==================================")    

#use  for multiple pattern
for i in range (1,6):
    for  j in range(1,6):
        if i==2:
           print("@" , end=" ")
        else:
            print("*" , end=" ")
    print()
print("==================================")    
    
# use for number pattern
for i in range (1,6):
    for j in range(1,6):
       print(j, end=" ")
    print()
print("==================================")    
 
    
# use for number pattern row wise
for i  in range (1,6):
    for j in range (1,6):
        print(i , end=" ") ##### for row wise
    print()
print("==================================")    
 
#use star pattern
for i in range (1,6):
    for j in range(1,6):
        print("*", end=" ")
    print()

print("==================================")    
 
# even number using for loop
for i in range(1,11):
        if i%2==0:
          print(i)

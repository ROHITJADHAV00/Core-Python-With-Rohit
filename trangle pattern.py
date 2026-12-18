
print("=================================================")

##day 2n = for loop trangle top to bootom use for space sathi
for i in  range(1,6):
    for j in range (6,1,-1):#---- j loop fkta space deto kiti phije left side ne 
        print(end=" ")
    for j in range(1,i):
            print("*",end=" ")
    print()
print("============================================")

# top to botomp  (top trangle )
for i in range (1,6):
    for j in range (0,i):
        print("*",end="  ")
    print()
print('=======================')

#bootomp to top traingle
for i in range (4,0,-1):
    for j in range(i):
        print("*" ,end="  ")
    print()

print("===============piramid=========")

# piramid use
for i in range (1,10):
    for j in range (6,1,-1):
        print( end=" ")
    for k in range(1,i):
        print("*",end="  ")
    print()
    
print("========= ulta piramid==============")
for i in  range(10,0,-1):
    for j in range(10,0,-1):
        print(end=" ")
    for k in range(1,i):
        print("*" , end="  ")
    print()

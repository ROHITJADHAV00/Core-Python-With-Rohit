# day 2n = for loop
for i in  range(1,6):
    for j in range(0):
        print(end="  ")
        for k in range(1,i):
            print(" * ",end=" ")
    print()


rows = 5

for i in range(1, rows + 1):
    for j in range(i):
        print("*", end=" ")
    print()























# chrachter pattteren aaaa/bbbbb/cccc
# in this aplya r1c1= value same phije asel ter AND vaprtat ani 2 thikani sathi or vaprtat oky 
# ani purn r1c1 valules phije asel ter or vaprtat 
for i in range (1,6):
    for j in range (69,64,-1):
        #if i==3:
            #print("@" , end=" ")
        if i==5 and j==65: 
            print("@" , end=" ")
        else:
             print(chr(j) , end=" ")
    print()
print("======================================" )
# 

#assci value retun E to A
for i in range (69,64  ,-1):
    for j in range (1,6):
        if j==3:
            print("$" , end=" ")
        elif i==67:
            print("@" , end=" ")
        else:
            print(chr(i) , end=" ")
    print()
print("======================================")
# change in column
for i in range (1,6):
    for j in range (5,0,-1):       
        print(j , end=" ")
    print()


print("==========================================")
#decrement of number////// change in row 
for i in range (5,0,-1):
    for j in range (1,6):
        print(i,end=" ")
    print()

    
print("=====================================")
# without value taknya peksha range 65 to 70 deu
for i in range (65,70):
    for j in range (1,6):
        print(chr(i),end="  ")
    print()
print("=========================")  
#for column pattern + 64 use krtoy apan
for i in range(1,6):
    for j in range(1,6):
        print(chr(64 + j),end="  ")
    print()


# for row for charachter pattern
for i in range (1,6):
    for j in range(1,6):
        print(chr(64 + i),end=" ")
    print()


# for number sequence eothout use varible thisişweong code for itteration logig less 
for i in range(1,6):
    for j in range(1,6):
        print(i,end="")
    print()

 



#user for number sequence
x=0
for i in range (1,5):
    for j in range(1,6):
        print(x  , end=" ")
        x+=2 
    print()





#star peinting
for i in range (1,5):
    for j in range (1,5):    
       print("*",end=" ") 
       if j==2:
           print("#",end=" ") 
       elif i==3:
           print("&",end=" ") 
       
    print()

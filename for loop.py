#adii python
#for loop havimng three value(1,2,3)
                               #1= start value ,
                               #2= end value
                             #3=step value=  increment value







print("=======================================nested for loop  woeking imp 4 condition ===============================================================")
print ("======================================= condtion for icondition=4     ================================================================")
#condition=4 for i iteartion sathi 
for i in range(1,6):
    for j in range(1,3):
      print(i)   ###( i iteration hoil 11/22/33/44/55=5 vela iteration hoil tycha oky )

      

print ("=======================================third condtion for j condition=3       ================================================================")

# condition=3 only j  print 
for i in range(1,6):
    for j in range (1,3):
        print(j)   ####... ithe j iteration honnar ahe 5 vela okky karan varcha loop range (1,6)
                    ## output is (12/12/12/12/12/12= 6 vela)


print ("======================================= pass keyward condition=2================================================================")

# pass key word condition=2
for i in range(1,3):
    print(i) ######## fkta i iteration hoil
    for j in range(1,3):
        pass #........... jar print krycha nasel tevha pass use krtat
    
    
 


print ("=======================================  condition=1     ================================================================")


# nested for loop (loop inside loop) condition=1

for i in range(1,3):    
    print("==rohit==" ,i)# ithe i cha iterationh hoil 1/2= 2 vela
    for j in range(1,3):
        print("jadhav",j)# ithe i teration sobt j hoil range 1,3  ahe okky
                         # output is = 1,1 2/2,1 2 oky smjla asa work krta 
    


 
print ("====================================== even number program       ================================================================")


## even number addision
x=0
for i in range(11):
      if i %2 ==0:
        x= x+i 
        print("sum of even number is =",x)
        
        
print ("=======================================multiplication table       ================================================================")
       
 #multiplication table
num= int(input("enter any number="))
if num >0:
    print("valid number ")

    for i in range(1,11):
        print(f"{num} *{i} = {num * i}")#f string use 
        
else:
    print("number is invalid,==number enter between 1 to 11==== ")




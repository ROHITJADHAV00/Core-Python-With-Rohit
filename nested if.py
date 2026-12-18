#ADDINO PYTHON
## nested if madhata yala (if madhe if) asne yala nested if mhantat
#ADMISION PROCES

e= "wellcome RJ education clg of sci "
print(e)
age=int(input("enter your age "))
if age>=18 and age<= 25 :
        print("you are eligible for admision")
        marks=int(input("eneter your markse="))

        if marks>= 90 :
                  print("you easily admmison in our collge")
                  print(1,"open caste")
                  print(2,"obc caste")
                  print(3,"nt,sc,st")
    

                  caste=input("enter your caste ")
                  if caste==1:
                      print("you will pay 1k only")
                  elif caste==2:
                      print("you will pay 500k")
                  elif caste==3:
                      print("your admision free")
                  else:
                      print("your caste invalid")
        
                      
        elif marks>=70:
             print("you  will pay 2lakh and no caste for this seat")
        elif marks >50:
            print("you will pay donation 5lakh")

            
            print("enter your document")
            
            listof_document="adharacard / 10th result/ lc of school"

            print(listof_document)

            document=input("enter above documents")
            if document == listof_document:
                print("document verfird , addmision procced succesful")
            else:
                print("document not verified,addmison processes not succesful")
            
        

else:
    print("you are not eligible")
             
                  
        
# new code 
#if marks >=90:
    print("your are elible for addmision")
    print("your are eligible for admison following categary are to get scholoarships for free admision")
    print(1,"open")
    print(2,"obc")
    print(3,"nt/sc/st")
    cast=input("enter your caste ...1-4")
    if caste ==1:
        print("you need to pay 1000")
    elif caste==2:
        print("you ned to pay 5000")
    elif caste ==3:
        print("you need to pay 2000")
    else:
        print("invalid caste")

   # elif marks>70:
        print("you will pay 5lakh")
          
               
     #elif marks>70:
        print("you pay fee 50000")
        
     #elif marks>60:
     #sprint("you pay fee 2lakh")
     #else:
         #("addmison fail")
#else:
    print("your are not eliligible for addnmision")
        
 




e=("enter card,wellcome to hdfc  atm")
print(e)
atmpin=int(input("enter pin"))

if atmpin ==5000:
    print("password correct")
    
    bank=150
    print("bank balance is=",bank)
   
    withd=int(input("enter witdarwal amount"))

    if withd < 100:
        print("amount should be greate tha Rs=100")
    else:
        if bank >0:
            bank -=withd
            print("reaming balance is =",bank)
            print("transaction is sucessful")
        else:
            print("insufficient fund")
    
    
else:
   print("pass icorect")


#end of code 
    #if withd > 0:
     # if bank>0:
      # bank-=withd
       #print("reamaing amount will be=",bank)
    #else:
        #print("insufficent fund")
#else:
    #print("password is incorrect")


##new code
e = ("enter card, wellcome to hdfc atm")
print(e)

atmpin = int(input("enter pin"))

if atmpin == 5000:
    print("atm password correct")

    bank = 5000
    print("bank balance is =", bank)

    withd = int(input("enter withdrawal amount"))

else:
    print("password is incorrect")




#atm machine
bank=15000
print("bank balance is ",bank)
atmpin=input("enter pin")
wi= int(input("enter withderwal= "))
if atmpin==5000:
    if w>0:
      if bank >wi:
        print(bank-wi)
    else:
        print("insufficent fund")
else:
    print("password incorect")






# apan od mashe if cha madhe if lihu shakto smjla ka 

   #bank withdarwal system
bank=5000
print("bank avialable  balance is =",bank) 
wi=int(input("enter withdrwal amouny="))
if wi>0:
    if bank > wi:
        bank -=wi
        print("amount required",bank)
    else:
        print("insufficebeny funds")
else:
    print("transaction invalid")




## nested if madhata yala (if madhe if) asne yala nested if mhantat 

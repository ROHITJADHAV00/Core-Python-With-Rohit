
#ollld code 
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
    

                  caste=int(input("enter your caste ="))
                  if caste == 1:
                      print("you will pay 1k only")
                      print("print adhar number")
                      adharcard=input("enter your adhar number")
                      if len(adharcard)== 12:
                          print("valid adhar number")
                          print("payment method")
                          print(1,"cash")
                          print(2,"online")
                          print(3,"inttallment")

                          payment_method=int(input("enter payment method="))
                          if payment_method == 1:
                              print("cash payment methode use,admison fee fel")
                                
                          elif payment_method ==2:
                              print("online payment method")
       
                          elif payment_method ==3:
                              print("installment")
                          else:
                              print("invalid transaction")
                   

                          total_fees=20000
                          reqiured_amount=0
                          paid_fee= int(input("enter amout to be pay"))
                          if paid_fee >=1000:
                              print("amount will  be accepted")
                              remaining_amount = total_fees - paid_fee
                              print("Remaining fees =", remaining_amount)

                          
                
                          else:  
                              print("ivalid amount")
                      else:
                          print("valid")
                      
                    
                  elif caste == 2:
                      print("you will pay 500k")
                  elif caste == 3:
                      print("your admision free")
                  else:
                      print("your caste invalid")
        
                      
        elif marks>=70:
             print("you  will pay 2lakh and no caste for this seat")
        elif marks >50:
             print("you will pay donation 5lakh")
             
        
            
        listof_document ="adharacard / 10th result/ lc of school"

        print(listof_document)

        document=input("enter above documents=")
        if document == listof_document :
            print("document verfird , addmision procced succesful")
            print("thank you have nice day")
        else:
         print("document not verified,addmison processes not succesful")
         
            
        
             
else:
    print("you are not eligible")
             




##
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
             





#ollld code 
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
    

                  caste=int(input("enter your caste ="))
                  if caste == 1:
                      print("you will pay 1k only")
                  elif caste == 2:
                      print("you will pay 500k")
                  elif caste == 3:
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
             

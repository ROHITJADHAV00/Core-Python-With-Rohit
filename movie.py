 #movie theater  system


m="wellcome to rohit cinema theaters"
print(m)
print(1,"dhurunder")
print(2,"indian")
print(3,"apsara ali")
print(4,"chala hava yeudya")
total_price=0
moviename=''
quantity=0
ticket_price=0

moves=int(input("enter  or watch movies="))
if moves >0:
    print("booking start")
    if moves ==1:
       moviename="dhurunder"
       print("movie is=",moviename)
       print("show time is 2.35")
       ticket_price=2500
       print("price is",ticket_price)
       price=int(input("enter your price="))
       if price==2500:
           print("valid price")
           quantity=int(input("enter qyantity"))
           total_price= price*quantity
           
           if total_price== price*quantity:
              print("total price",total_price)
              print("ticket sucessful book ")
       else:
          print("======1Plzz Enter Valid price======")

    

    if moves ==2:
       moviename="indian"
       print("movie is=",moviename)
       print("show time will b 9am")
       ticket_price=350
       print("price is",ticket_price)
       price=int(input("enter your price="))
       if price==350:
           print("valid price")
           quantity=int(input("enter qyantity"))
           total_price= price*quantity
           
           if total_price== price*quantity:
              print("total price",total_price)
              print("ticket sucessful book ")
       else:
         print("======2Plzz Enter Valid Price======")
    
        
     
       

    


    if moves ==3:
       moviename="apsara ali"
       print("movie is=",moviename)
       print("show time will b 9am")
       ticket_price=250
       print("price is",ticket_price)
       price=int(input("enter your price="))
       if price==250:
           print("valid price")
           quantity=int(input("enter qyantity"))
           total_price= price*quantity
           
           if total_price== price*quantity:
              print("total price",total_price)
              print("ticket sucessful book ")
       else:
         print("======3Plzz Enter valid Price======")

    



    if moves ==4:
       moviename="indian"
       print("movie is=",moviename)
       
       print("show time will b 9am")
       ticket_price=550
       print("price is",ticket_price)
       price=int(input("enter your price="))
       if price==550:
           print("valid price")
           quantity=int(input("enter qyantity"))
           total_price= price*quantity
           
           if total_price== price*quantity:
              print("total price",total_price)
              print("ticket sucessful book ")
           else:

              print("================Movie bill========")
              print("moviename=," ,moviename)
              print("ticket_price is=", ticket_price )
              print("quantity tota is=", quantity)
              print("total price=", total_price)
              print("=====Thank You Have Nice Day")
       else:
          print("======4Plzz Enter Valid Price======")



          

else:
  print("======invalid movie=====")

print("================Movie bill========")
print("moviename=," ,moviename)
print("quantity tota is=", quantity)
print("total price=", total_price)
print("=====Thank You Have Nice Day")




    

    
        
        






    

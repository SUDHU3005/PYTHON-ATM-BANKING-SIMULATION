#ATM BANK SIMULATION
#THE PIN DOESN"T STORE
pin=0000
current_pin=int(input("ENTER YOUR PIN CODE:"))
if current_pin==pin:
   balance=10000
   print("---------WELCOME TO SUDHU'S BANK!-----------")
   print("1.CHECK BALANCE")
   print("2.WITHDRAWL MONEY")
   print("3.DEPOSIT MONEY")
   print("4.PIN CHANGE")
   print("5.EXIT")

   while True:
     choice=input("ENTER YOUR CHOICE:")
     if choice =="1":
    
         print("YOUR BALANCE IS ",balance)
     elif choice =="2":
          bal=int(input("ENTER..HOW MUCH YOU WANT TO WITHDRAWL:"))
          if bal<=0:
              print("INVALID AMOUNT")
          elif bal>balance:
              print("INSUFFICENT BALANCE")
          else:
              balance=balance-bal
              print("YOUR BALANCE IS :",balance) 
     elif choice =="3":
        dep=int(input("HOW MUCH AMOUNT DO YOU WANT TO DEPOSIT:"))
        if dep<=0:
            print("INVALID AMOUNT")
        else:
            balance+= dep
            print("DEPOSIT SUCESSFULLY\n. YOUR BALANCE IS",balance)

     elif choice=="4":
        current_pin=int(input("ENTER YOUR CURRENT PIN:"))
        if current_pin==pin:
           new_pin=int(input("ENTER NEW PIN:"))
           pin=new_pin
           print("PIN CHANGED SUCESSFULLY! ")
        else :
             print("INCORRECT PIN!")

     elif choice =="5":
         print("THANKS FOR USING SUDHU'S BANK!")
         break
     else:
        print("INVALID CHOICE")
else:
   print("INCORRECT PIN")


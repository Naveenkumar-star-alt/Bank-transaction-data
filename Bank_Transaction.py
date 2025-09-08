import sqlite3
import time
connect =sqlite3.connect("Bank_Transaction.db")
cursor=connect.cursor()



####  CREATE A TABLE USING SQL QUERY
# cursor.execute("create  table Bank (Acc_num number(10) primary key,name varchar(32) not null, cell_num number(10) unique, address varchar(50) not null,balance number(10,4) default(1000),gender varchar(6) not null, dob date not null, pin varchar(32), acc_type varchar(16) not null,pan char(10) not null unique)")


####  INSERT THE DATA TO THE TABLE 
# cursor.execute('''insert into bank (Acc_num,name,cell_num,address,gender,dob,acc_type,pan)
#                 values(9345932131,'Naveen',7997516126,'ameerpat','Male','30-11-2002','current','FVGPR1233K')''')

# connect.commit()
   
## TO INCREMENT THE ACCOUNT NUMBER WHILE ADD THE ACCOUNT 
def acc_number():
    data=cursor.execute("select Acc_num from bank").fetchall()
    data.sort(reverse=True)
    a=data[0][0]
    a+=1
    return a

### TO CREATE NEW  ACCOUNT  
def acc_create(name,phone,gender,dob,acc_type,address,pan):
    cursor.execute(f"insert into bank(Acc_num,name,cell_num,address,gender,dob,acc_type,pan)values({acc_number()},'{name}','{phone}','{address}','{gender}','{dob}','{acc_type}','{pan}')")
    connect.commit()
    print("Your Account is successfully created")


### TO GENERATE THE PIN FOR THE PARTICULAR ACCOUNT NUMBER USING NUMBER AND ACCOUNT NUMBER
def pin_gen(acc,phone):
    try:
        data=cursor.execute(f"select cell_num from bank where Acc_num ={acc}").fetchone()    
    except Exception as e:
        print(e)
    if data:
        if phone == data[0]:
            pin=int(input("Enter the pin : "))
            cpin=int(input("Enter conform pin : "))
            if pin==cpin:
                cursor.execute(f"update bank set pin = {pin} where Acc_num ={acc}") 
                connect.commit()
                print("The pin is successfully added")
            else:
                print("The pin is invalid")
        else:
            print("The phone number is not macth")
    else:
        print("The account don't match ..")


### TO CHECK THE BALANCE 
def bal(acc,pin):
   
    data=cursor.execute(f"select pin, balance from bank where Acc_num=={acc} ").fetchone()
    if data:
        if pin==data[0]:
            print("Loading....")
            time.sleep(3)
            print(f"The balance of your account is : ₹ {data[1]} /-")
        else:
            print("The pin is incorrect")
    else:
        print("The account is not exist ")            


## TO DEPOSIT THE AMOUNT TO ACCOUNT
def deposit(acc,pin):
    data=cursor.execute(f"select pin, balance from bank where Acc_num=={acc} ").fetchone()
    if data:
        if pin==data[0]:
            amt=float(input("Enter the amount : "))
            if amt>=100 and amt <=1000000:
                print("Loading....")
                time.sleep(3)
                update_amount=amt+data[1]
                cursor.execute(f"update bank set balance ={update_amount} where Acc_num={acc}").fetchone()
                connect.commit()
                print(f"The balance is ₹ {update_amount} /-")
            else:
                print("The amount should more than 100 and below 10,000,00")
        else:
            print("Pin is not correct")
    else:
        print("The account is not exist")                


### TO WITHDRAW AMOUNT FOR THE ACCOUNT
def withdraw(acc,pin):
    data=cursor.execute(f"select pin, balance from bank where Acc_num=={acc} ").fetchone()
    if data:
        if pin==data[0]:
            amt=float(input("Enter the amount : "))
            if amt>=100 and amt <=1000000:
                print("Loading....")
                time.sleep(3)
                update_amount=data[1]-amt
                cursor.execute(f"update bank set balance ={update_amount} where Acc_num={acc}").fetchone()
                connect.commit()
                print(f"The balance is ₹ {update_amount} /-")
            else:
                print("The amount should more than 100 and below 10,000,00")
        else:
            print("Pin is not correct")
    else:
        print("The account is not exist")  


## TRANSFOR TO THE MONEY FOR ONE ACCOUNT TO ANOTHER ACCOUNT
def transfor(acc,pin):
    data1=cursor.execute(f"select pin, balance from bank where Acc_num={acc} ").fetchone()
    if data1:
        if data1[0]==pin:
            t_acc=int(input("Enter the account number where your transfor money : "))
            data2=cursor.execute(f"select balance from bank where Acc_num = {t_acc}").fetchone()
            if data2:
                amt=float(input("Enter the amount : "))
                if amt<=data1[1] and amt>0:
                    print("Loading....")
                    time.sleep(3)
                    bal=data1[1]-amt
                    cursor.execute(f"update bank set balance = {bal} where Acc_num={acc}")
                    connect.commit()
                    t_bal=data2[0]+amt
                    cursor.execute(f"update bank set balance ={t_bal} where Acc_num={t_acc}")
                    connect.commit()
                    print("Transaction successfull")
                else:
                    print("The amount is not valid ")
            else:
                print("The reciver account is not exist")
        else:
            print("Pin is incorrect")
    else:
        print("The account is exist")                            


### SELECT THE OPESTION TO PERFORM THE OPERATION ON BANK ACCOUNT
opstion=int(input("Select the below one \n 1)Account Create \n 2)Pin genarate \n 3)Balance check \n 4)Deposit \n 5)Withdraw \n 6)Transfer  : "))

while True:
    if opstion==1:
        name=input("Enter the name : ")
        phone=int(input("Enter the Phone number : "))
        a=input("Enter the Gender 'F' or 'M' :").lower()
        if a=='F':
            gender="Female"
        else:
            gender="Male"
        dob=input("Enter the date of birth : ")
        address=input("Enter the address of your living : ")
        acc=input("Select account type 1)Saving account \n 2)current account .")
        if acc==1:
            acc_type="Saving Account"
        else:
            acc_type="Current account"
        pan=input("Enter your pan number : ")
        acc_create(name=name,phone=phone,gender=gender,dob=dob,acc_type=acc_type,address=address,pan=pan) 

    elif opstion==2:
        num=int(input("Enter the account number : "))
        phone=int(input("Enter the phone number : ")) 
        pin_gen(acc=num,phone=phone)
        break

    elif opstion==3:
        num=input("Enter account number : ")
        pin=input("Enter the pin : ") 
        bal(num,pin)
        break
                
    elif opstion==4:
        num=input("Enter the account number : ")
        pin=input("Enter the pin  : ")
        deposit(num,pin) 
        break              

    elif opstion==5:
        num=input("Enter the account number : ")
        pin=input("Enter the pin  : ")
        withdraw(num,pin)
        break               


    elif opstion==6:
        num=input("Enter the account number : ")
        pin=input("Enter the pin  : ")
        transfor(num,pin) 
        break  

    else:
        break 


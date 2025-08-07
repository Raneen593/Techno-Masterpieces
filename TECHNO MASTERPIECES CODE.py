import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root"
)

cursor=db.cursor()
cursor.execute("CREATE DATABASE Bank")
cursor.execute("USE Bank")


cursor.execute("""
CREATE TABLE user_information (
    account_number INT(8),
    name VARCHAR(50),
    national_id VARCHAR(14),
    degree VARCHAR(100),
    balance FLOAT
)""")

info= "INSERT INTO user_information (account_number,name,national_id,degree,balance) VALUES(%s,%s,%s,%s,%s)"
val= [ (11111, "Mariam", 30504041100705 , "Bachelor", 500000),
      (111455, "Marry", 30504041100709, "Master", 600000),
      (234556, "Abrar", 30504041100567, "STEM", 67899999),
      (98765, "John", 30504041100888, "PhD", 750000),
      (445566, "Emma", 30504041100999, "Bachelor", 550000),
      (778899, "Oliver", 30504041101111, "Master", 620000) ]
cursor.executemany(info,val)
db.commit()

cursor.execute("""
CREATE TABLE withdraw_Deposit (
    account_number INT(8),
    deposit FLOAT,
    withdraw FLOAT, 
    balance FLOAT ,
    date VARCHAR(10)
)""")

cursor.execute("""
CREATE TABLE Transfer_money (
    sender_account_number INT(8),
    receiver_account_number INT(8),
    amount FLOAT,
    balance_sender FLOAT,
    date VARCHAR(10)
)""")


class Bank:
    def __init__(self, account_number):
        self.account_number = account_number

    def withdraw(self, amount, date):
        cursor.execute("SELECT balance FROM user_information  WHERE account_number = %s", (self.account_number,))
        results = cursor.fetchone()  
        balance = results[0]  
        if amount <= balance:
            balance -= amount
            print(f"Withdrawal of {amount} successfully completed in {date}. New balance is {balance}")
            msql = "UPDATE user_information SET balance = %s WHERE account_number = %s"
            vall = (balance, self.account_number)
            cursor.execute(msql, vall)
            db.commit()
            sql = "INSERT INTO withdraw_deposit (account_number, deposit, withdraw, balance, date) VALUES (%s, %s, %s, %s, %s)"
            val = (self.account_number, 0, amount, balance, date)
            cursor.execute(sql, val)
            db.commit()
        else:
            print("Insufficient funds")
        print()

    def Deposit(self, amount, date):
        cursor.execute("SELECT balance FROM user_information  WHERE account_number = %s", (self.account_number,))
        results = cursor.fetchone()  
        balance = results[0]  
        balance += amount
        print(f"The Total Balance In Your Account after deposite {amount} in {date} is : {balance}")
        msql = "UPDATE user_information SET balance = %s WHERE account_number = %s"
        vall = (balance, self.account_number)
        cursor.execute(msql, vall)
        db.commit()
        sql = "INSERT INTO withdraw_deposit (account_number, deposit, withdraw, balance, date) VALUES (%s, %s, %s, %s, %s)"
        val = (self.account_number,amount,0, balance, date)
        cursor.execute(sql, val)
        db.commit()
        print()

    def transfer_money(self, receiver_account_number, amount,date):
        cursor.execute("SELECT balance FROM user_information  WHERE account_number = %s", (self.account_number,))
        results = cursor.fetchone()  
        balance = results[0]  
        if self.account_number == receiver_account_number:
            print("Cannot transfer money to the same account")
            return
        if amount > balance:
            print("Insufficient funds")
            return
        balance-=amount
        sql="UPDATE user_information SET balance = %s WHERE account_number= %s"
        val = (balance,self.account_number)
        cursor.execute(sql,val)
        db.commit()
        msql="INSERT INTO Transfer_money (sender_account_number,receiver_account_number,amount,balance_sender,date)VALUES (%s,%s,%s,%s,%s)"
        vall=(self.account_number,receiver_account_number ,amount, balance,date)
        cursor.execute(msql,vall)
        db.commit() 
        print(f"Transfer of {amount} from {self.account_number} to {receiver_account_number} successfully completed in {date} your current balance is {balance}.")
        print()

    def get_report(self):
        print("your Report")
        print("your withdraw & Deposite Transactions: ")
        q1="SELECT * FROM withdraw_deposit WHERE account_number=%s"
        v1=(self.account_number,)
        cursor.execute(q1,v1)
        rows1 = cursor.fetchall()
        for x in rows1:
            print(x) 
        print()    
        print("your Transfer money Transactions: ")    
        sql = "SELECT * FROM Transfer_money WHERE sender_account_number=%s"
        val=(self.account_number,)
        cursor.execute(sql,val)
        myresult = cursor.fetchall()
        for x in myresult:
            print(x)  
        print()    
        cursor.execute("SELECT balance FROM user_information WHERE account_number = %s", (self.account_number,))
        balance = cursor.fetchone()[0]
        print(f"Your current balance is: {balance}")      
        print()

client1=Bank(111455)
client1.withdraw(500, "12-8-2023")
client1.withdraw(100, "12-9-2023")
client1.Deposit(200, "5-4-2024")
client1.transfer_money(23456, 500, "4-4-2024")
client1.get_report()
print("------------------------------------------------------------------------------")
client4 = Bank(445566)
client4.withdraw(100, "11-3-2024")
client4.transfer_money(68456, 1000, "15-1-2024")
client4.get_report()



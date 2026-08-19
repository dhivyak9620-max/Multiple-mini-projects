from db_config import get_connection, print_rows

def task10_menu():
    while True:
        print("\n--- TASK 10: BANK / TCL ---")
        print("1.Create Account  2.Deposit  3.Withdraw  4.Transfer  5.Balance  6.History  0.Back")
        ch=input("Choice: "); con=get_connection(); cur=con.cursor()
        try:
            if ch=="1":
                cur.execute("INSERT INTO Accounts(Customer_Name,Account_Type,Balance) VALUES(%s,%s,%s)",(input("Name: "),input("Type: "),float(input("Opening balance: ")))); con.commit()
            elif ch=="2":
                aid=int(input("Account ID: ")); amount=float(input("Amount: ")); con.start_transaction()
                if amount<=0: raise ValueError("Invalid amount.")
                cur.execute("UPDATE Accounts SET Balance=Balance+%s WHERE Account_ID=%s",(amount,aid))
                cur.execute("INSERT INTO Transactions(Account_ID,Transaction_Type,Amount) VALUES(%s,'DEPOSIT',%s)",(aid,amount)); con.commit()
            elif ch=="3":
                aid=int(input("Account ID: ")); amount=float(input("Amount: ")); con.start_transaction()
                cur.execute("SELECT Balance FROM Accounts WHERE Account_ID=%s FOR UPDATE",(aid,)); row=cur.fetchone()
                if not row or row[0]<amount: raise ValueError("Insufficient balance.")
                cur.execute("UPDATE Accounts SET Balance=Balance-%s WHERE Account_ID=%s",(amount,aid))
                cur.execute("INSERT INTO Transactions(Account_ID,Transaction_Type,Amount) VALUES(%s,'WITHDRAW',%s)",(aid,amount)); con.commit()
            elif ch=="4":
                sender=int(input("Sender ID: ")); receiver=int(input("Receiver ID: ")); amount=float(input("Amount: ")); con.start_transaction()
                cur.execute("SELECT Balance FROM Accounts WHERE Account_ID=%s FOR UPDATE",(sender,)); s=cur.fetchone()
                cur.execute("SELECT Account_ID FROM Accounts WHERE Account_ID=%s FOR UPDATE",(receiver,)); r=cur.fetchone()
                if not s or not r or s[0]<amount: raise ValueError("Invalid account or insufficient balance.")
                cur.execute("UPDATE Accounts SET Balance=Balance-%s WHERE Account_ID=%s",(amount,sender))
                cur.execute("UPDATE Accounts SET Balance=Balance+%s WHERE Account_ID=%s",(amount,receiver))
                cur.execute("INSERT INTO Transactions(Account_ID,Transaction_Type,Amount) VALUES(%s,'TRANSFER OUT',%s)",(sender,amount))
                cur.execute("INSERT INTO Transactions(Account_ID,Transaction_Type,Amount) VALUES(%s,'TRANSFER IN',%s)",(receiver,amount))
                con.commit(); print("Transfer successful - COMMIT.")
            elif ch=="5":
                cur.execute("SELECT * FROM Accounts WHERE Account_ID=%s",(int(input("Account ID: ")),)); print_rows(cur.fetchall(),["ID","Customer","Type","Balance"])
            elif ch=="6":
                cur.execute("SELECT * FROM Transactions WHERE Account_ID=%s ORDER BY Transaction_ID DESC",(int(input("Account ID: ")),)); print_rows(cur.fetchall(),["ID","Account","Type","Amount","Date"])
            elif ch=="0": break
        except Exception as e: con.rollback(); print("ROLLBACK:",e)
        finally: cur.close(); con.close()

if __name__=="__main__": task10_menu()

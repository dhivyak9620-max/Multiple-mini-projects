from db_config import get_connection, print_rows

def task3_menu():
    while True:
        print("\n--- TASK 3: LIBRARY ---")
        print("1.Add Book  2.View  3.Search  4.Issue  5.Return  6.Join History  0.Back")
        ch=input("Choice: "); con=get_connection(); cur=con.cursor()
        try:
            if ch=="1":
                data=(input("Book: "),input("Author: "),input("Category: "),int(input("Copies: ")))
                cur.execute("INSERT INTO Books(Book_Name,Author,Category,Available_Copies) VALUES(%s,%s,%s,%s)",data); con.commit()
            elif ch=="2":
                cur.execute("SELECT * FROM Books"); print_rows(cur.fetchall(),["ID","Book","Author","Category","Copies"])
            elif ch=="3":
                cur.execute("SELECT * FROM Books WHERE Book_Name LIKE %s",(f"%{input('Search: ')}%",))
                print_rows(cur.fetchall(),["ID","Book","Author","Category","Copies"])
            elif ch=="4":
                sid=int(input("Student ID: ")); bid=int(input("Book ID: ")); con.start_transaction()
                cur.execute("SELECT Available_Copies FROM Books WHERE Book_ID=%s FOR UPDATE",(bid,)); row=cur.fetchone()
                if not row or row[0]<=0: raise ValueError("Book unavailable.")
                cur.execute("UPDATE Books SET Available_Copies=Available_Copies-1 WHERE Book_ID=%s",(bid,))
                cur.execute("INSERT INTO Borrowing(Student_ID,Book_ID,Issue_Date) VALUES(%s,%s,CURDATE())",(sid,bid)); con.commit()
            elif ch=="5":
                bid=int(input("Borrow ID: ")); con.start_transaction()
                cur.execute("SELECT Book_ID FROM Borrowing WHERE Borrow_ID=%s AND Return_Date IS NULL FOR UPDATE",(bid,)); row=cur.fetchone()
                if not row: raise ValueError("Borrow record not found.")
                cur.execute("UPDATE Borrowing SET Return_Date=CURDATE(),Fine=GREATEST(DATEDIFF(CURDATE(),Issue_Date)-14,0)*5 WHERE Borrow_ID=%s",(bid,))
                cur.execute("UPDATE Books SET Available_Copies=Available_Copies+1 WHERE Book_ID=%s",(row[0],)); con.commit()
            elif ch=="6":
                cur.execute("""SELECT s.Student_Name,b.Book_Name,br.Issue_Date,br.Return_Date,br.Fine
                               FROM Borrowing br JOIN LibraryStudents s ON br.Student_ID=s.Student_ID JOIN Books b ON br.Book_ID=b.Book_ID""")
                print_rows(cur.fetchall(),["Student","Book","Issue","Return","Fine"])
            elif ch=="0": break
        except Exception as e: con.rollback(); print("ROLLBACK:",e)
        finally: cur.close(); con.close()

if __name__=="__main__": task3_menu()

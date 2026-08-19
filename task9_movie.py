from db_config import get_connection, print_rows

def task9_menu():
    while True:
        print("\n--- TASK 9: MOVIE BOOKING ---")
        print("1.View Movies  2.Add Movie  3.Register Customer  4.Book  5.Cancel  6.View  7.Report  0.Back")
        ch=input("Choice: "); con=get_connection(); cur=con.cursor()
        try:
            if ch=="1":
                cur.execute("SELECT * FROM Movies"); print_rows(cur.fetchall(),["ID","Movie","Language","Genre","Price","Seats"])
            elif ch=="2":
                data=(input("Movie: "),input("Language: "),input("Genre: "),float(input("Price: ")),int(input("Seats: ")))
                cur.execute("INSERT INTO Movies(Movie_Name,Language,Genre,Ticket_Price,Available_Seats) VALUES(%s,%s,%s,%s,%s)",data); con.commit()
            elif ch=="3":
                cur.execute("INSERT INTO MovieCustomers(Customer_Name,Phone,Email) VALUES(%s,%s,%s)",(input("Name: "),input("Phone: "),input("Email: "))); con.commit()
            elif ch=="4":
                cid=int(input("Customer ID: ")); mid=int(input("Movie ID: ")); tickets=int(input("Tickets: ")); con.start_transaction()
                cur.execute("SELECT Ticket_Price,Available_Seats FROM Movies WHERE Movie_ID=%s FOR UPDATE",(mid,)); row=cur.fetchone()
                if not row or row[1]<tickets: raise ValueError("Insufficient seats.")
                total=row[0]*tickets; cur.execute("UPDATE Movies SET Available_Seats=Available_Seats-%s WHERE Movie_ID=%s",(tickets,mid))
                cur.execute("INSERT INTO MovieBookings(Customer_ID,Movie_ID,No_of_Tickets,Total_Amount) VALUES(%s,%s,%s,%s)",(cid,mid,tickets,total)); con.commit(); print("Total:",total)
            elif ch=="5":
                bid=int(input("Booking ID: ")); con.start_transaction(); cur.execute("SELECT Movie_ID,No_of_Tickets FROM MovieBookings WHERE Booking_ID=%s FOR UPDATE",(bid,)); row=cur.fetchone()
                if not row: raise ValueError("Booking not found.")
                cur.execute("UPDATE Movies SET Available_Seats=Available_Seats+%s WHERE Movie_ID=%s",(row[1],row[0])); cur.execute("DELETE FROM MovieBookings WHERE Booking_ID=%s",(bid,)); con.commit()
            elif ch=="6":
                cur.execute("""SELECT b.Booking_ID,c.Customer_Name,m.Movie_Name,b.No_of_Tickets,b.Booking_Date,b.Total_Amount
                               FROM MovieBookings b JOIN MovieCustomers c ON b.Customer_ID=c.Customer_ID JOIN Movies m ON b.Movie_ID=m.Movie_ID""")
                print_rows(cur.fetchall(),["Booking","Customer","Movie","Tickets","Date","Total"])
            elif ch=="7":
                cur.execute("""SELECT m.Movie_Name,SUM(b.No_of_Tickets),SUM(b.Total_Amount),
                               RANK() OVER (ORDER BY SUM(b.Total_Amount) DESC)
                               FROM MovieBookings b JOIN Movies m ON b.Movie_ID=m.Movie_ID
                               GROUP BY m.Movie_ID,m.Movie_Name""")
                print_rows(cur.fetchall(),["Movie","Tickets Sold","Revenue","Rank"])
            elif ch=="0": break
        except Exception as e: con.rollback(); print("ROLLBACK:",e)
        finally: cur.close(); con.close()

if __name__=="__main__": task9_menu()

from db_config import get_connection, print_rows

def task7_menu():
    while True:
        print("\n--- TASK 7: BUS BOOKING ---")
        print("1.View Buses  2.Search Route  3.Book  4.Cancel  5.View Bookings  0.Back")
        ch=input("Choice: "); con=get_connection(); cur=con.cursor()
        try:
            if ch=="1":
                cur.execute("SELECT * FROM Buses"); print_rows(cur.fetchall(),["ID","Bus","Source","Destination","Total","Available","Price"])
            elif ch=="2":
                cur.execute("SELECT * FROM Buses WHERE Source=%s AND Destination=%s",(input("Source: "),input("Destination: "))); print_rows(cur.fetchall(),["ID","Bus","Source","Destination","Total","Available","Price"])
            elif ch=="3":
                pid=int(input("Passenger ID: ")); bid=int(input("Bus ID: ")); seats=int(input("Seats: ")); con.start_transaction()
                cur.execute("SELECT Available_Seats,Ticket_Price FROM Buses WHERE Bus_ID=%s FOR UPDATE",(bid,)); row=cur.fetchone()
                if not row or row[0]<seats: raise ValueError("Not enough seats.")
                total=row[1]*seats; cur.execute("UPDATE Buses SET Available_Seats=Available_Seats-%s WHERE Bus_ID=%s",(seats,bid))
                cur.execute("INSERT INTO BusBookings(Passenger_ID,Bus_ID,No_of_Seats,Total_Amount) VALUES(%s,%s,%s,%s)",(pid,bid,seats,total)); con.commit(); print("Total:",total)
            elif ch=="4":
                bid=int(input("Booking ID: ")); con.start_transaction(); cur.execute("SELECT Bus_ID,No_of_Seats FROM BusBookings WHERE Booking_ID=%s FOR UPDATE",(bid,)); row=cur.fetchone()
                if not row: raise ValueError("Booking not found.")
                cur.execute("UPDATE Buses SET Available_Seats=Available_Seats+%s WHERE Bus_ID=%s",(row[1],row[0])); cur.execute("DELETE FROM BusBookings WHERE Booking_ID=%s",(bid,)); con.commit()
            elif ch=="5":
                cur.execute("""SELECT bb.Booking_ID,p.Passenger_Name,b.Bus_Name,b.Source,b.Destination,bb.No_of_Seats,bb.Total_Amount
                               FROM BusBookings bb JOIN Passengers p ON bb.Passenger_ID=p.Passenger_ID JOIN Buses b ON bb.Bus_ID=b.Bus_ID""")
                print_rows(cur.fetchall(),["Booking","Passenger","Bus","Source","Destination","Seats","Total"])
            elif ch=="0": break
        except Exception as e: con.rollback(); print("ROLLBACK:",e)
        finally: cur.close(); con.close()

if __name__=="__main__": task7_menu()

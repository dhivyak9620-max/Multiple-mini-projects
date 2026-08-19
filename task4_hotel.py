from db_config import get_connection, print_rows
from datetime import datetime

def task4_menu():
    while True:
        print("\n--- TASK 4: HOTEL ---")
        print("1.Available Rooms  2.Add Customer  3.Book  4.Cancel  5.Bill  0.Back")
        ch=input("Choice: "); con=get_connection(); cur=con.cursor()
        try:
            if ch=="1":
                cur.execute("SELECT * FROM Rooms WHERE Status='AVAILABLE'"); print_rows(cur.fetchall(),["ID","Room","Type","Price","Status"])
            elif ch=="2":
                cur.execute("INSERT INTO HotelCustomers(Customer_Name,Phone,Email) VALUES(%s,%s,%s)",(input("Name: "),input("Phone: "),input("Email: "))); con.commit()
            elif ch=="3":
                cid=int(input("Customer ID: ")); rid=int(input("Room ID: ")); cin=input("Check-in YYYY-MM-DD: "); cout=input("Check-out YYYY-MM-DD: ")
                con.start_transaction(); cur.execute("SELECT Price,Status FROM Rooms WHERE Room_ID=%s FOR UPDATE",(rid,)); room=cur.fetchone()
                if not room or room[1]!="AVAILABLE": raise ValueError("Room unavailable.")
                days=(datetime.strptime(cout,"%Y-%m-%d")-datetime.strptime(cin,"%Y-%m-%d")).days
                if days<=0: raise ValueError("Invalid dates.")
                total=days*room[0]
                cur.execute("INSERT INTO Bookings(Customer_ID,Room_ID,Check_In,Check_Out,Total_Amount) VALUES(%s,%s,%s,%s,%s)",(cid,rid,cin,cout,total))
                cur.execute("UPDATE Rooms SET Status='BOOKED' WHERE Room_ID=%s",(rid,)); con.commit(); print("Bill:",total)
            elif ch=="4":
                bid=int(input("Booking ID: ")); con.start_transaction(); cur.execute("SELECT Room_ID FROM Bookings WHERE Booking_ID=%s FOR UPDATE",(bid,)); row=cur.fetchone()
                if not row: raise ValueError("Booking not found.")
                cur.execute("UPDATE Rooms SET Status='AVAILABLE' WHERE Room_ID=%s",(row[0],)); cur.execute("DELETE FROM Bookings WHERE Booking_ID=%s",(bid,)); con.commit()
            elif ch=="5":
                cur.execute("""SELECT b.Booking_ID,c.Customer_Name,r.Room_Number,b.Check_In,b.Check_Out,
                               DATEDIFF(b.Check_Out,b.Check_In),b.Total_Amount FROM Bookings b
                               JOIN HotelCustomers c ON b.Customer_ID=c.Customer_ID JOIN Rooms r ON b.Room_ID=r.Room_ID
                               WHERE b.Booking_ID=%s""",(int(input("Booking ID: ")),))
                print_rows(cur.fetchall(),["Booking","Customer","Room","In","Out","Days","Bill"])
            elif ch=="0": break
        finally: cur.close(); con.close()

if __name__=="__main__": task4_menu()

from db_config import get_connection, print_rows

def task2_menu():
    while True:
        print("\n--- TASK 2: RESTAURANT ---")
        print("1.Menu  2.Add Food  3.Place Order  4.History  5.Cancel  0.Back")
        ch=input("Choice: "); con=get_connection(); cur=con.cursor()
        try:
            if ch=="1":
                cur.execute("SELECT * FROM Food"); print_rows(cur.fetchall(),["ID","Food","Category","Price","Stock"])
            elif ch=="2":
                data=(input("Food: "),input("Category: "),float(input("Price: ")),int(input("Quantity: ")))
                cur.execute("INSERT INTO Food(Food_Name,Category,Price,Available_Quantity) VALUES(%s,%s,%s,%s)",data); con.commit()
            elif ch=="3":
                customer=input("Customer: "); fid=int(input("Food ID: ")); qty=int(input("Quantity: "))
                con.start_transaction()
                cur.execute("SELECT Price,Available_Quantity FROM Food WHERE Food_ID=%s FOR UPDATE",(fid,))
                row=cur.fetchone()
                if not row or row[1]<qty: raise ValueError("Insufficient stock.")
                total=row[0]*qty
                cur.execute("UPDATE Food SET Available_Quantity=Available_Quantity-%s WHERE Food_ID=%s",(qty,fid))
                cur.execute("INSERT INTO RestaurantOrders(Customer_Name,Food_ID,Quantity,Total_Amount) VALUES(%s,%s,%s,%s)",(customer,fid,qty,total))
                con.commit(); print("Order placed. Total:",total)
            elif ch=="4":
                cur.execute("""SELECT o.Order_ID,o.Customer_Name,f.Food_Name,o.Quantity,o.Total_Amount,o.Order_Date
                               FROM RestaurantOrders o JOIN Food f ON o.Food_ID=f.Food_ID""")
                print_rows(cur.fetchall(),["Order","Customer","Food","Qty","Total","Date"])
            elif ch=="5":
                oid=int(input("Order ID: ")); con.start_transaction()
                cur.execute("SELECT Food_ID,Quantity FROM RestaurantOrders WHERE Order_ID=%s FOR UPDATE",(oid,))
                row=cur.fetchone()
                if not row: raise ValueError("Order not found.")
                cur.execute("UPDATE Food SET Available_Quantity=Available_Quantity+%s WHERE Food_ID=%s",(row[1],row[0]))
                cur.execute("DELETE FROM RestaurantOrders WHERE Order_ID=%s",(oid,))
                con.commit(); print("Cancelled.")
            elif ch=="0": break
        except Exception as e: con.rollback(); print("ROLLBACK:",e)
        finally: cur.close(); con.close()

if __name__=="__main__": task2_menu()

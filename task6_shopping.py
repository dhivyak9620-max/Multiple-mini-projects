from db_config import get_connection, print_rows

def task6_menu():
    while True:
        print("\n--- TASK 6: ONLINE SHOPPING ---")
        print("1.Products  2.Search  3.Place Order  4.View Orders  5.Cancel  0.Back")
        ch=input("Choice: "); con=get_connection(); cur=con.cursor()
        try:
            if ch=="1":
                cur.execute("SELECT * FROM Products"); print_rows(cur.fetchall(),["ID","Product","Category","Price","Stock"])
            elif ch=="2":
                cur.execute("SELECT * FROM Products WHERE Product_Name LIKE %s",(f"%{input('Search: ')}%",)); print_rows(cur.fetchall(),["ID","Product","Category","Price","Stock"])
            elif ch=="3":
                cid=int(input("Customer ID: ")); pid=int(input("Product ID: ")); qty=int(input("Quantity: ")); con.start_transaction()
                cur.execute("SELECT Price,Stock FROM Products WHERE Product_ID=%s FOR UPDATE",(pid,)); row=cur.fetchone()
                if not row or row[1]<qty: raise ValueError("Insufficient stock.")
                total=row[0]*qty; cur.execute("UPDATE Products SET Stock=Stock-%s WHERE Product_ID=%s",(qty,pid))
                cur.execute("INSERT INTO ShopOrders(Customer_ID,Total_Amount) VALUES(%s,%s)",(cid,total)); con.commit(); print("Order placed:",total)
            elif ch=="4":
                cur.execute("SELECT * FROM ShopOrders"); print_rows(cur.fetchall(),["Order","Customer","Date","Total"])
            elif ch=="5":
                cur.execute("DELETE FROM ShopOrders WHERE Order_ID=%s",(int(input("Order ID: ")),)); con.commit(); print("Cancelled.")
            elif ch=="0": break
        except Exception as e: con.rollback(); print("Order Failed / ROLLBACK:",e)
        finally: cur.close(); con.close()

if __name__=="__main__": task6_menu()

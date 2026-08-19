from db_config import get_connection, print_rows

def task5_menu():
    while True:
        print("\n--- TASK 5: EMPLOYEE SALARY ---")
        print("1.Add  2.View  3.Update Salary  4.Search  5.Report  0.Back")
        ch=input("Choice: "); con=get_connection(); cur=con.cursor()
        try:
            if ch=="1":
                data=(input("Name: "),input("Department: "),float(input("Salary: ")),input("Joining date YYYY-MM-DD: "))
                cur.execute("INSERT INTO Employees(Employee_Name,Department,Salary,Joining_Date) VALUES(%s,%s,%s,%s)",data); con.commit()
            elif ch=="2":
                cur.execute("SELECT * FROM Employees"); print_rows(cur.fetchall(),["ID","Name","Department","Salary","Joining"])
            elif ch=="3":
                cur.execute("UPDATE Employees SET Salary=%s WHERE Employee_ID=%s",(float(input("New salary: ")),int(input("Employee ID: ")))); con.commit()
            elif ch=="4":
                cur.execute("SELECT * FROM Employees WHERE Employee_ID=%s",(int(input("Employee ID: ")),)); print_rows(cur.fetchall(),["ID","Name","Department","Salary","Joining"])
            elif ch=="5":
                cur.execute("SELECT COUNT(*),AVG(Salary),MAX(Salary),MIN(Salary),SUM(Salary) FROM Employees"); print_rows(cur.fetchall(),["Count","Average","Highest","Lowest","Total Expense"])
                cur.execute("SELECT Department,COUNT(*),SUM(Salary),AVG(Salary),MAX(Salary),MIN(Salary) FROM Employees GROUP BY Department")
                print_rows(cur.fetchall(),["Department","Count","Sum","Avg","Max","Min"])
            elif ch=="0": break
        finally: cur.close(); con.close()

if __name__=="__main__": task5_menu()

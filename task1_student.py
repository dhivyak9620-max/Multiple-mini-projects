from db_config import get_connection, print_rows

def task1_menu():
    while True:
        print("\n--- TASK 1: STUDENT MANAGEMENT ---")
        print("1.Add  2.View  3.Search  4.Update  5.Delete  0.Back")
        ch=input("Choice: ")
        con=get_connection(); cur=con.cursor()
        try:
            if ch=="1":
                data=(input("Name: "),input("Department: "),input("Email: "),input("Phone: "),int(input("Age: ")))
                cur.execute("INSERT INTO Students(Student_Name,Department,Email,Phone,Age) VALUES(%s,%s,%s,%s,%s)",data)
                con.commit(); print("Student added.")
            elif ch=="2":
                cur.execute("SELECT * FROM Students")
                print_rows(cur.fetchall(),["ID","Name","Department","Email","Phone","Age"])
            elif ch=="3":
                cur.execute("SELECT * FROM Students WHERE Student_ID=%s",(int(input("Student ID: ")),))
                print_rows(cur.fetchall(),["ID","Name","Department","Email","Phone","Age"])
            elif ch=="4":
                sid=int(input("Student ID: "))
                data=(input("Name: "),input("Department: "),input("Email: "),input("Phone: "),int(input("Age: ")),sid)
                cur.execute("UPDATE Students SET Student_Name=%s,Department=%s,Email=%s,Phone=%s,Age=%s WHERE Student_ID=%s",data)
                con.commit(); print("Student updated.")
            elif ch=="5":
                cur.execute("DELETE FROM Students WHERE Student_ID=%s",(int(input("Student ID: ")),))
                con.commit(); print("Student deleted.")
            elif ch=="0": break
        finally: cur.close(); con.close()

if __name__=="__main__": task1_menu()

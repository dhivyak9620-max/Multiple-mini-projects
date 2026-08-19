from db_config import get_connection, print_rows

def task8_menu():
    while True:
        print("\n--- TASK 8: HOSPITAL ---")
        print("1.Add Patient  2.Add Doctor  3.View Doctors  4.Book  5.Cancel  6.History  0.Back")
        ch=input("Choice: "); con=get_connection(); cur=con.cursor()
        try:
            if ch=="1":
                cur.execute("INSERT INTO Patients(Patient_Name,Age,Phone) VALUES(%s,%s,%s)",(input("Name: "),int(input("Age: ")),input("Phone: "))); con.commit()
            elif ch=="2":
                cur.execute("INSERT INTO Doctors(Doctor_Name,Specialization,Consultation_Fee) VALUES(%s,%s,%s)",(input("Doctor: "),input("Specialization: "),float(input("Fee: ")))); con.commit()
            elif ch=="3":
                cur.execute("SELECT * FROM Doctors"); print_rows(cur.fetchall(),["ID","Doctor","Specialization","Fee"])
            elif ch=="4":
                cur.execute("INSERT INTO Appointments(Patient_ID,Doctor_ID,Appointment_Date) VALUES(%s,%s,%s)",(int(input("Patient ID: ")),int(input("Doctor ID: ")),input("Date/time YYYY-MM-DD HH:MM:SS"))); con.commit()
            elif ch=="5":
                cur.execute("UPDATE Appointments SET Status='CANCELLED' WHERE Appointment_ID=%s",(int(input("Appointment ID: ")),)); con.commit()
            elif ch=="6":
                cur.execute("""SELECT p.Patient_Name,d.Doctor_Name,d.Specialization,a.Appointment_Date,a.Status
                               FROM Appointments a JOIN Patients p ON a.Patient_ID=p.Patient_ID JOIN Doctors d ON a.Doctor_ID=d.Doctor_ID""")
                print_rows(cur.fetchall(),["Patient","Doctor","Specialization","Date","Status"])
            elif ch=="0": break
        finally: cur.close(); con.close()

if __name__=="__main__": task8_menu()

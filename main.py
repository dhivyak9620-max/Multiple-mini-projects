from task1_student import task1_menu
from task2_restaurant import task2_menu
from task3_library import task3_menu
from task4_hotel import task4_menu
from task5_employee import task5_menu
from task6_shopping import task6_menu
from task7_bus import task7_menu
from task8_hospital import task8_menu
from task9_movie import task9_menu
from task10_bank import task10_menu

def main():
    while True:
        print("\n" + "="*55)
        print("10 SQL + PYTHON PRACTICE TASKS")
        print("="*55)
        print("1. Student Management")
        print("2. Restaurant Food Ordering")
        print("3. Library Management")
        print("4. Hotel Room Booking")
        print("5. Employee Salary Management")
        print("6. Online Shopping")
        print("7. Bus Ticket Booking")
        print("8. Hospital Appointment")
        print("9. Movie Ticket Booking")
        print("10. Bank Account Management")
        print("0. Exit")
        choice = input("Enter task number: ")

        if choice == "1": task1_menu()
        elif choice == "2": task2_menu()
        elif choice == "3": task3_menu()
        elif choice == "4": task4_menu()
        elif choice == "5": task5_menu()
        elif choice == "6": task6_menu()
        elif choice == "7": task7_menu()
        elif choice == "8": task8_menu()
        elif choice == "9": task9_menu()
        elif choice == "10": task10_menu()
        elif choice == "0":
            print("Program closed.")
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()

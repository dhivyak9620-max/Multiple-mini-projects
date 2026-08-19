CREATE DATABASE IF NOT EXISTS training_tasks;
USE training_tasks;

-- ============================================================
-- TASK 1 - STUDENT MANAGEMENT
-- ============================================================
CREATE TABLE Students (
    Student_ID INT PRIMARY KEY AUTO_INCREMENT,
    Student_Name VARCHAR(100) NOT NULL,
    Department VARCHAR(50),
    Email VARCHAR(100),
    Phone VARCHAR(15),
    Age INT
);

INSERT INTO Students (Student_Name, Department, Email, Phone, Age) VALUES
('Arun Kumar','Computer Science','arun@gmail.com','9876543210',21),
('Priya Devi','Commerce','priya@gmail.com','9876543211',22);

-- ============================================================
-- TASK 2 - RESTAURANT FOOD ORDERING
-- ============================================================
CREATE TABLE Food (
    Food_ID INT PRIMARY KEY AUTO_INCREMENT,
    Food_Name VARCHAR(100) NOT NULL,
    Category VARCHAR(50),
    Price DECIMAL(10,2) NOT NULL,
    Available_Quantity INT DEFAULT 0
);

CREATE TABLE RestaurantOrders (
    Order_ID INT PRIMARY KEY AUTO_INCREMENT,
    Customer_Name VARCHAR(100),
    Food_ID INT,
    Quantity INT,
    Total_Amount DECIMAL(10,2),
    Order_Date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (Food_ID) REFERENCES Food(Food_ID)
);

INSERT INTO Food (Food_Name, Category, Price, Available_Quantity) VALUES
('Chicken Biryani','Main Course',180,10),
('Paneer Fried Rice','Main Course',150,8);

-- ============================================================
-- TASK 3 - LIBRARY MANAGEMENT
-- ============================================================
CREATE TABLE Books (
    Book_ID INT PRIMARY KEY AUTO_INCREMENT,
    Book_Name VARCHAR(150) NOT NULL,
    Author VARCHAR(100),
    Category VARCHAR(50),
    Available_Copies INT DEFAULT 0
);

CREATE TABLE LibraryStudents (
    Student_ID INT PRIMARY KEY AUTO_INCREMENT,
    Student_Name VARCHAR(100),
    Department VARCHAR(50)
);

CREATE TABLE Borrowing (
    Borrow_ID INT PRIMARY KEY AUTO_INCREMENT,
    Student_ID INT,
    Book_ID INT,
    Issue_Date DATE,
    Return_Date DATE NULL,
    Fine DECIMAL(10,2) DEFAULT 0,
    FOREIGN KEY (Student_ID) REFERENCES LibraryStudents(Student_ID),
    FOREIGN KEY (Book_ID) REFERENCES Books(Book_ID)
);

INSERT INTO Books (Book_Name, Author, Category, Available_Copies) VALUES
('Python Basics','John Smith','Programming',3),
('SQL Fundamentals','David Lee','Database',2);

INSERT INTO LibraryStudents (Student_Name, Department) VALUES
('Kavin','CSE'),
('Meena','IT');

-- ============================================================
-- TASK 4 - HOTEL ROOM BOOKING
-- ============================================================
CREATE TABLE Rooms (
    Room_ID INT PRIMARY KEY AUTO_INCREMENT,
    Room_Number VARCHAR(10) UNIQUE,
    Room_Type VARCHAR(50),
    Price DECIMAL(10,2),
    Status VARCHAR(20) DEFAULT 'AVAILABLE'
);

CREATE TABLE HotelCustomers (
    Customer_ID INT PRIMARY KEY AUTO_INCREMENT,
    Customer_Name VARCHAR(100),
    Phone VARCHAR(15),
    Email VARCHAR(100)
);

CREATE TABLE Bookings (
    Booking_ID INT PRIMARY KEY AUTO_INCREMENT,
    Customer_ID INT,
    Room_ID INT,
    Check_In DATE,
    Check_Out DATE,
    Total_Amount DECIMAL(10,2),
    FOREIGN KEY (Customer_ID) REFERENCES HotelCustomers(Customer_ID),
    FOREIGN KEY (Room_ID) REFERENCES Rooms(Room_ID)
);

INSERT INTO Rooms (Room_Number, Room_Type, Price, Status) VALUES
('101','Single',1500,'AVAILABLE'),
('201','Deluxe',2500,'AVAILABLE');

-- ============================================================
-- TASK 5 - EMPLOYEE SALARY MANAGEMENT
-- ============================================================
CREATE TABLE Employees (
    Employee_ID INT PRIMARY KEY AUTO_INCREMENT,
    Employee_Name VARCHAR(100),
    Department VARCHAR(50),
    Salary DECIMAL(12,2),
    Joining_Date DATE
);

INSERT INTO Employees (Employee_Name, Department, Salary, Joining_Date) VALUES
('Ravi','IT',45000,'2025-01-10'),
('Anitha','HR',40000,'2025-03-15');

-- ============================================================
-- TASK 6 - ONLINE SHOPPING
-- ============================================================
CREATE TABLE ShopCustomers (
    Customer_ID INT PRIMARY KEY AUTO_INCREMENT,
    Customer_Name VARCHAR(100),
    Email VARCHAR(100),
    Phone VARCHAR(15)
);

CREATE TABLE Products (
    Product_ID INT PRIMARY KEY AUTO_INCREMENT,
    Product_Name VARCHAR(100),
    Category VARCHAR(50),
    Price DECIMAL(10,2),
    Stock INT
);

CREATE TABLE ShopOrders (
    Order_ID INT PRIMARY KEY AUTO_INCREMENT,
    Customer_ID INT,
    Order_Date DATETIME DEFAULT CURRENT_TIMESTAMP,
    Total_Amount DECIMAL(10,2),
    FOREIGN KEY (Customer_ID) REFERENCES ShopCustomers(Customer_ID)
);

INSERT INTO ShopCustomers (Customer_Name, Email, Phone) VALUES
('Arun','arunshop@gmail.com','9000000001'),
('Priya','priyashop@gmail.com','9000000002');

INSERT INTO Products (Product_Name, Category, Price, Stock) VALUES
('Wireless Mouse','Electronics',750,10),
('Keyboard','Electronics',1200,5);

-- ============================================================
-- TASK 7 - BUS TICKET BOOKING
-- ============================================================
CREATE TABLE Buses (
    Bus_ID INT PRIMARY KEY AUTO_INCREMENT,
    Bus_Name VARCHAR(100),
    Source VARCHAR(100),
    Destination VARCHAR(100),
    Total_Seats INT,
    Available_Seats INT,
    Ticket_Price DECIMAL(10,2)
);

CREATE TABLE Passengers (
    Passenger_ID INT PRIMARY KEY AUTO_INCREMENT,
    Passenger_Name VARCHAR(100),
    Phone VARCHAR(15)
);

CREATE TABLE BusBookings (
    Booking_ID INT PRIMARY KEY AUTO_INCREMENT,
    Passenger_ID INT,
    Bus_ID INT,
    No_of_Seats INT,
    Booking_Date DATETIME DEFAULT CURRENT_TIMESTAMP,
    Total_Amount DECIMAL(10,2),
    FOREIGN KEY (Passenger_ID) REFERENCES Passengers(Passenger_ID),
    FOREIGN KEY (Bus_ID) REFERENCES Buses(Bus_ID)
);

INSERT INTO Buses (Bus_Name, Source, Destination, Total_Seats, Available_Seats, Ticket_Price) VALUES
('Chennai Express','Chennai','Bangalore',40,40,650),
('Tamil Travels','Chennai','Madurai',45,45,550);

-- ============================================================
-- TASK 8 - HOSPITAL APPOINTMENT
-- ============================================================
CREATE TABLE Patients (
    Patient_ID INT PRIMARY KEY AUTO_INCREMENT,
    Patient_Name VARCHAR(100),
    Age INT,
    Phone VARCHAR(15)
);

CREATE TABLE Doctors (
    Doctor_ID INT PRIMARY KEY AUTO_INCREMENT,
    Doctor_Name VARCHAR(100),
    Specialization VARCHAR(100),
    Consultation_Fee DECIMAL(10,2)
);

CREATE TABLE Appointments (
    Appointment_ID INT PRIMARY KEY AUTO_INCREMENT,
    Patient_ID INT,
    Doctor_ID INT,
    Appointment_Date DATETIME,
    Status VARCHAR(20) DEFAULT 'BOOKED',
    FOREIGN KEY (Patient_ID) REFERENCES Patients(Patient_ID),
    FOREIGN KEY (Doctor_ID) REFERENCES Doctors(Doctor_ID)
);

INSERT INTO Patients (Patient_Name, Age, Phone) VALUES
('Suresh',35,'9000000011'),
('Lakshmi',29,'9000000012');

INSERT INTO Doctors (Doctor_Name, Specialization, Consultation_Fee) VALUES
('Dr. Kumar','Cardiologist',800),
('Dr. Priya','Dermatologist',600);

-- ============================================================
-- TASK 9 - MOVIE TICKET BOOKING
-- ============================================================
CREATE TABLE Movies (
    Movie_ID INT PRIMARY KEY AUTO_INCREMENT,
    Movie_Name VARCHAR(150),
    Language VARCHAR(50),
    Genre VARCHAR(50),
    Ticket_Price DECIMAL(10,2),
    Available_Seats INT
);

CREATE TABLE MovieCustomers (
    Customer_ID INT PRIMARY KEY AUTO_INCREMENT,
    Customer_Name VARCHAR(100),
    Phone VARCHAR(15),
    Email VARCHAR(100)
);

CREATE TABLE MovieBookings (
    Booking_ID INT PRIMARY KEY AUTO_INCREMENT,
    Customer_ID INT,
    Movie_ID INT,
    No_of_Tickets INT,
    Booking_Date DATETIME DEFAULT CURRENT_TIMESTAMP,
    Total_Amount DECIMAL(10,2),
    FOREIGN KEY (Customer_ID) REFERENCES MovieCustomers(Customer_ID),
    FOREIGN KEY (Movie_ID) REFERENCES Movies(Movie_ID)
);

INSERT INTO Movies (Movie_Name, Language, Genre, Ticket_Price, Available_Seats) VALUES
('Vettaiyan','Tamil','Action',200,50),
('Retro','Tamil','Drama',180,40);

-- ============================================================
-- TASK 10 - BANK ACCOUNT MANAGEMENT
-- ============================================================
CREATE TABLE Accounts (
    Account_ID INT PRIMARY KEY AUTO_INCREMENT,
    Customer_Name VARCHAR(100),
    Account_Type VARCHAR(30),
    Balance DECIMAL(15,2) DEFAULT 0
);

CREATE TABLE Transactions (
    Transaction_ID INT PRIMARY KEY AUTO_INCREMENT,
    Account_ID INT,
    Transaction_Type VARCHAR(30),
    Amount DECIMAL(15,2),
    Transaction_Date DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (Account_ID) REFERENCES Accounts(Account_ID)
);

INSERT INTO Accounts (Customer_Name, Account_Type, Balance) VALUES
('Arun','Savings',50000),
('Priya','Savings',30000);

-- ============================================================
-- REPORT / JOIN EXAMPLES
-- ============================================================

-- Task 3 JOIN
SELECT s.Student_Name, b.Book_Name, br.Issue_Date, br.Return_Date, br.Fine
FROM Borrowing br
JOIN LibraryStudents s ON br.Student_ID = s.Student_ID
JOIN Books b ON br.Book_ID = b.Book_ID;

-- Task 5 aggregate report
SELECT COUNT(*) AS Total_Employees,
       AVG(Salary) AS Average_Salary,
       MAX(Salary) AS Highest_Salary,
       MIN(Salary) AS Lowest_Salary,
       SUM(Salary) AS Total_Salary_Expense
FROM Employees;

SELECT Department,
       COUNT(*) AS Employee_Count,
       SUM(Salary) AS Department_Salary,
       AVG(Salary) AS Average_Salary,
       MAX(Salary) AS Highest_Salary,
       MIN(Salary) AS Lowest_Salary
FROM Employees
GROUP BY Department;

-- Task 8 JOIN
SELECT p.Patient_Name, d.Doctor_Name, d.Specialization,
       a.Appointment_Date, a.Status
FROM Appointments a
JOIN Patients p ON a.Patient_ID = p.Patient_ID
JOIN Doctors d ON a.Doctor_ID = d.Doctor_ID;

-- Task 9 RANK() report
SELECT m.Movie_Name,
       SUM(b.No_of_Tickets) AS Total_Tickets_Sold,
       SUM(b.Total_Amount) AS Total_Revenue,
       RANK() OVER (ORDER BY SUM(b.Total_Amount) DESC) AS Movie_Rank
FROM MovieBookings b
JOIN Movies m ON b.Movie_ID = m.Movie_ID
GROUP BY m.Movie_ID, m.Movie_Name;

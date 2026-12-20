Q1. One-to-One Relationship

Create two tables: person and passport.

Requirements:
1. Person table: id, name, age.
2. Passport table: id, passport_number, person_id.
3. Make person_id a foreign key referencing person(id).
4. Ensure one person can have only one passport.
5. Insert 10 persons and 10 passports.

create table Person(id int primary key auto_increment,name varchar(50) not null,age int(2) check(age>=18) not null);
create table Passport(id int primary key auto_increment, passport_number varchar(20) not null unique,person_id int , foreign key (person_id) references Person(id));

INSERT INTO Person (name, age)
VALUES
('Vikas', 21),
('Rahul', 22),
('Aman', 23),
('Priya', 20),
('Neha', 24),
('Rohit', 25),
('Anjali', 22),
('Karan', 26),
('Pooja', 21),
('Arjun', 23);

INSERT INTO Passport (passport_number, person_id)
VALUES
('P10001', 1),
('P10002', 2),
('P10003', 3),
('P10004', 4),
('P10005', 5),
('P10006', 6),
('P10007', 7),
('P10008', 8),
('P10009', 9),
('P10010', 10);

select Person.id,Person.name,Person.age,Passport.passport_number from Person inner join Passport ON Person.id=Passport.person_id;


Q2. One-to-Many Relationship

Create two tables: department and employee.

Requirements:
1. Department: id, department_name.
2. Employee: id, name, salary, department_id.
3. One department can have multiple employees.
4. Insert 5 departments and 20 employees.
5. Write a query to display employees along with their department names.

create table department(id int primary key, department_name varchar(50) not null);
create table employee(emp_id int primary key,name varchar(50) not NULL, salary int not null, dept_id int not null, foreign key dept_id references department(id));

CREATE TABLE Student (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE Course (
    id INT PRIMARY KEY AUTO_INCREMENT,
    course_name VARCHAR(100) NOT NULL,
    duration INT NOT NULL
);

CREATE TABLE Student_Course (
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    enrollment_date DATE NOT NULL,

    PRIMARY KEY (student_id, course_id),

    FOREIGN KEY (student_id)
    REFERENCES Student(id),

    FOREIGN KEY (course_id)
    REFERENCES Course(id)
);

Q4. Mapping Identification

Identify the relationship and justify your answer:
1. Country and State.
2. Student and College (assuming each student belongs to one college).
3. Student and Course.
4. Employee and Employee ID Card (assuming each employee has one unique ID card).
5. Category and Product.

One-to-Many – One country can have multiple states.
Many-to-One – Multiple students can belong to one college
Many-to-Many – One student can enroll in multiple courses, and one course can have multiple students.
One-to-One – Each employee has one unique ID card.
One-to-Many – One category can contain multiple products.


Part 2: SQL Views (15 Marks)
Use the following tables:

employee(id, name, salary, department_id)

department(id, department_name)

CREATE TABLE department (id INT PRIMARY KEY AUTO_INCREMENT, department_name VARCHAR(50) NOT NULL);
CREATE TABLE employee (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(50) NOT NULL, salary INT NOT NULL, department_id INT, FOREIGN KEY (department_id) REFERENCES department(id));

Q5. Create a view named employee_details that displays employee ID, name, salary and department name.

CREATE VIEW employee_details AS SELECT e.id, e.name, e.salary, d.department_name FROM employee e INNER JOIN department d ON e.department_id = d.id;

Q6. Retrieve all records from employee_details.
select * from employee_details;

Q7. Create a view named high_salary_employees that displays employees whose salary is greater than 50,000.
CREATE VIEW high_salary_employees AS SELECT * FROM employee WHERE salary > 50000;
SELECT * FROM high_salary_employees;

Q8. Update an employee's salary through the high_salary_employees view.
UPDATE high_salary_employees SET salary = 65000 WHERE id = 1;
SELECT * FROM high_salary_employees;

Q9. Create a view named it_employees that displays only employees working in the IT department.
CREATE VIEW it_employees AS SELECT e.id, e.name, e.salary, d.department_name FROM employee e INNER JOIN department d ON e.department_id = d.id WHERE d.department_name = 'IT';


Q10. Try inserting a new employee through the employee_details view. Check whether MySQL allows the operation. Explain why.
INSERT INTO employee_details (name, salary, department_name) VALUES ('Karan', 55000, 'IT'); error bcz we are using joins to create a table its constraint thats why its only readable.

Q11. Create a view named department_salary_summary displaying:
- Department name
- Total employees
- Average salary
- Maximum salary
- Minimum salary

CREATE VIEW department_salary_summary AS SELECT d.department_name, COUNT(e.id) AS total_employees, AVG(e.salary) AS average_salary, MAX(e.salary) AS maximum_salary, MIN(e.salary) AS minimum_salary FROM department d INNER JOIN employee e ON d.id = e.department_id GROUP BY d.id, d.department_name;

SELECT * FROM department_salary_summary;



Q12. Try updating a record through department_salary_summary. Explain why it succeeds or fails.

UPDATE department_salary_summary SET average_salary = 70000 WHERE department_name = 'IT'; error bcz of join and aggregate func.

Q13. Display all views available in your database.

SHOW FULL TABLES WHERE TABLE_TYPE = 'VIEW';


Q14. Check whether a particular view is updatable using information_schema.VIEWS.
SELECT TABLE_NAME, IS_UPDATABLE FROM information_schema.VIEWS WHERE TABLE_SCHEMA = DATABASE();

Q15. Delete the view high_salary_employees.
DROP VIEW high_salary_employees;


Use these four tables:
customer(id, name, city)

orders(id, order_date, amount, customer_id)

product(id, product_name, price, category_id)

category(id, category_name)

CREATE TABLE customer (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(50) NOT NULL, city VARCHAR(50));
CREATE TABLE orders (id INT PRIMARY KEY AUTO_INCREMENT, order_date DATE, amount DECIMAL(10,2), customer_id INT, FOREIGN KEY (customer_id) REFERENCES customer(id));
CREATE TABLE category (id INT PRIMARY KEY AUTO_INCREMENT, category_name VARCHAR(50) NOT NULL);
CREATE TABLE product (id INT PRIMARY KEY AUTO_INCREMENT, product_name VARCHAR(100) NOT NULL, price DECIMAL(10,2), category_id INT, FOREIGN KEY (category_id) REFERENCES category(id));

INSERT INTO customer (name, city) VALUES ('Rahul', 'Indore'), ('Amit', 'Bhopal'), ('Priya', 'Ujjain'), ('Neha', 'Indore'), ('Karan', 'Delhi');
INSERT INTO category (category_name) VALUES ('Electronics'), ('Clothing'), ('Books'), ('Furniture');
INSERT INTO orders (order_date, amount, customer_id) VALUES ('2026-12-01', 25000, 1), ('2026-12-02', 1500, 2), ('2026-12-03', 5000, 1), ('2026-12-04', 12000, 3), ('2026-12-05', 3000, 4), ('2026-12-06', 8000, 5);
INSERT INTO product (product_name, price, category_id) VALUES ('Laptop', 55000, 1), ('Mobile', 25000, 1), ('T-Shirt', 800, 2), ('Jeans', 1500, 2), ('Python Book', 600, 3), ('Office Chair', 5000, 4);


Q16. INNER JOIN

Display customer names along with their order IDs and order amounts.

SELECT c.name, o.id, o.amount FROM customer c INNER JOIN orders o ON c.id = o.customer_id;


Q17. LEFT JOIN

Display all customers, including customers who have not placed any orders.
SELECT c.name, o.id, o.amount FROM customer c LEFT JOIN orders o ON c.id = o.customer_id;

Q18. RIGHT JOIN

Display all orders along with customer details, including orders that do not have a matching customer (if the schema permits such data).

SELECT c.name, c.city, o.id, o.order_date, o.amount FROM customer c RIGHT JOIN orders o ON c.id = o.customer_id;

Q19. Multiple Table JOIN

Display the following information:
- Customer name
- Order ID
- Order amount
- Product name
- Category name
For this question, create an additional order_item table:
order_item(
    id,
    order_id,
    product_id,
    quantity
)


CREATE TABLE order_item (id INT PRIMARY KEY AUTO_INCREMENT, order_id INT, product_id INT, quantity INT, FOREIGN KEY (order_id) REFERENCES orders(id), FOREIGN KEY (product_id) REFERENCES product(id));

SELECT c.name, o.id AS order_id, o.amount, p.product_name, cat.category_name FROM customer c INNER JOIN orders o ON c.id = o.customer_id INNER JOIN order_item oi ON o.id = oi.order_id INNER JOIN product p ON oi.product_id = p.id INNER JOIN category cat ON p.category_id = cat.id;


Q20. Self JOIN

Create an employee table with manager_id referencing employee.id.

Display employee names along with their manager names.

CREATE TABLE employee (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(50) NOT NULL, manager_id INT, FOREIGN KEY (manager_id) REFERENCES employee(id));


Q21. Aggregate JOIN

Display the total number of orders placed by each customer.
SELECT c.name, COUNT(o.id) AS total_orders FROM customer c LEFT JOIN orders o ON c.id = o.customer_id GROUP BY c.id, c.name;


Q22. GROUP BY with JOIN

Display department-wise employee count and average salary.
SELECT d.department_name, COUNT(e.id) AS total_employees, AVG(e.salary) AS average_salary FROM department d INNER JOIN employee e ON d.id = e.department_id GROUP BY d.id, d.department_name;

Q23. HAVING with JOIN

Display only those departments whose average salary is greater than 40,000.
SELECT d.department_name, AVG(e.salary) AS average_salary FROM department d INNER JOIN employee e ON d.id = e.department_id GROUP BY d.id, d.department_name HAVING AVG(e.salary) > 40000;


Q24. Multiple JOINs

Display student names, course names and enrollment dates using the student, course and student_course tables.
CREATE TABLE student (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(50) NOT NULL);
CREATE TABLE coursee (id INT PRIMARY KEY AUTO_INCREMENT, course_name VARCHAR(100) NOT NULL);
CREATE TABLE student_coursee (id INT PRIMARY KEY AUTO_INCREMENT, student_id INT, course_id INT, enrollment_date DATE, FOREIGN KEY (student_id) REFERENCES student(id), FOREIGN KEY (course_id) REFERENCES course(id));

SELECT s.name, c.course_name, sc.enrollment_date FROM student s INNER JOIN student_course sc ON s.id = sc.student_id INNER JOIN course c ON sc.course_id = c.id;


Q25. Find Records Without Matching Records

Write queries to find:
1. Customers who have never placed an order.
SELECT c.id, c.name FROM customer c LEFT JOIN orders o ON c.id = o.customer_id WHERE o.id IS NULL;
2. Products that have never been ordered.
SELECT p.id, p.product_name FROM product p LEFT JOIN order_item oi ON p.id = oi.product_id WHERE oi.id IS NULL;
3. Departments that have no employees.
SELECT d.id, d.department_name FROM department d LEFT JOIN employee e ON d.id = e.department_id WHERE e.id IS NULL;

Q26. ON DELETE CASCADE

Create the following tables with cascading delete:
CREATE TABLE country (
    id INT PRIMARY KEY AUTO_INCREMENT,
    country_name VARCHAR(100)
);

CREATE TABLE state (
    id INT PRIMARY KEY AUTO_INCREMENT,
    state_name VARCHAR(100),
    country_id INT,
    FOREIGN KEY (country_id)
    REFERENCES country(id)
    ON DELETE CASCADE
);


Insert sample records and delete one country.

Observe what happens to its associated states.
CREATE TABLE city (id INT PRIMARY KEY AUTO_INCREMENT, city_name VARCHAR(100), state_id INT, FOREIGN KEY (state_id) REFERENCES state(id) ON DELETE CASCADE);
CREATE TABLE country (id INT PRIMARY KEY AUTO_INCREMENT, country_name VARCHAR(100));
CREATE TABLE state (id INT PRIMARY KEY AUTO_INCREMENT, state_name VARCHAR(100), country_id INT, FOREIGN KEY (country_id) REFERENCES country(id) ON DELETE CASCADE);



Q27. Cascading Delete with Three Tables

Create:
- Country
- State
- City
Configure ON DELETE CASCADE on both foreign keys.

Delete one country and observe whether its states and cities are automatically deleted.


CREATE TABLE city (id INT PRIMARY KEY AUTO_INCREMENT, city_name VARCHAR(100), state_id INT, FOREIGN KEY (state_id) REFERENCES state(id) ON DELETE CASCADE);
DELETE FROM country WHERE country_name = 'Japan';

Delete one country and observe whether its states and cities are automatically deleted.

Q28. ON UPDATE CASCADE

Create two tables:
- Department
- Employee
Configure ON UPDATE CASCADE on the foreign key.

Update the department's primary key and observe the employee table
CREATE TABLE department_cascade (id INT PRIMARY KEY, department_name VARCHAR(50));
CREATE TABLE employee_cascade (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(50), department_id INT, FOREIGN KEY (department_id) REFERENCES department_cascade(id) ON UPDATE CASCADE);

UPDATE department_cascade SET id = 10 WHERE id = 1;
SELECT * FROM department_cascade;
SELECT * FROM employee_cascade;

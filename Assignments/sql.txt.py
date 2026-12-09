CREATE TABLE employee (
    id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    dob DATE,
    salary DECIMAL(10,2),
    gender ENUM('Male', 'Female', 'Other')
);


1. Insert a new employee named Rahul Sharma, born on 15 March 1998, with a salary of 45000 and gender Male.

insert into employee(id,first_name,last_name,dob,salary,gender) values(1,'Rahul','Sharma','1998-03-15',45000,'Male')

2. Insert five employee records using a single INSERT statement.

INSERT INTO employee (first_name, last_name, dob, salary, gender)
VALUES
('Aman', 'Verma', '1995-08-21', 55000.00, 'Male'),
('Priya', 'Patel', '1999-02-15', 48000.00, 'Female'),
('Rohit', 'Singh', '1997-11-10', 60000.00, 'Male'),
('Neha', 'Gupta', '2000-06-25', 52000.00, 'Female'),
('Sanjay', 'Singh', '1995-10-15', 25000.00, 'Male');

3. Insert an employee without specifying the ID.

insert into employee(first_name,last_name,dob,salary,gender) values('Vikas','Jadav','2004-05-27',60000,'Male');

4. Insert an employee with a NULL value in the DOB column.

INSERT INTO employee (first_name, last_name, dob, salary, gender) values('Ritik','Dhanotiya',NULL,850000,'Male');

5. Insert an employee with a salary of 60000 and gender Female.

INSERT INTO employee (first_name, last_name, dob, salary, gender) values('prachi','Rathore','2005-06-16',50000,'Female');

Part 2: SELECT Queries

6. Display all employee records.

select * from employee;

7. Display only first name and last name.

select first_name,last_name from employee;

8. Display first name, last name and salary.

select first_name,last_name,salary from employee;

9. Display employees in ascending order of salary.

select * from employee order by salary;

10. Display employees in descending order of DOB.

select * from employee order by dob desc;

11. Display the first five employee records.

select * from employee limit 5;

12. Display distinct gender values.

SELECT DISTINCT gender from employee;

Part 3: WHERE Clause

13. Fetch employees whose salary is greater than 50000.

select * from employee where salary>50000;

14. Fetch employees whose salary is less than 40000.

select * from employee where salary<40000;

15. Fetch employees whose gender is Male.

select * from employee where gender='Male';

16. Fetch employees whose salary is exactly 60000.

select * from employee where salary=60000;

17. Fetch employees whose gender is Female and salary is greater than 50000.

select * from employee where gender ='Female' and salary>50000;

18. Fetch employees whose salary is greater than 40000 OR gender is Male.

select * from employee where gender ='Male' and salary>40000;

19. Fetch employees whose salary is not equal to 50000.

select * from employee where salary!=50000;

20. Fetch employees whose DOB is before 1 January 1995.

select * from employee where dob<'1995-01-01';


Part 4: BETWEEN Operator
21. Fetch employees whose salary is between 40000 and 60000.

select * from employee where salary between 40000 and 60000;

22. Fetch employees whose DOB is between 1 January 1995 and 31 December 2000.

select * from employee where dob between '1995-01-01' and '2000-12-31';

23. Fetch employees whose salary is not between 50000 and 80000.

select * from employee where salary not between 50000 and 80000;

24. Fetch employees whose ID is between 5 and 15.

select * from employee where id  between 1 and 15;


Part 5: IN Operator
25. Fetch employees whose gender is either Male or Female.

select * from employee where gender in ('Male','Female');

26. Fetch employees whose salary is 45000, 55000 or 65000.

select * from employee where salary in (45000,55000,65000);

27. Fetch employees whose ID is 2, 5, 8, 12 or 15.

select * from employee where id in (2,5,8,12,15);

28. Fetch employees whose first name is Amit, Rahul, Priya or Sneha.

select * from employee where first_name in ('Amit','Priya','Sneha');

29. Fetch employees whose salary is not in 35000, 45000 and 55000.

select * from employee where salary not in (35000,45000,55000);


Part 6: LIKE Operator
30. Fetch employees whose first name starts with 'A'.

select * from employee where first_name like 'A%';

31. Fetch employees whose first name ends with 'a'.

select * from employee where first_name like '%a';

32. Fetch employees whose first name contains 'an'.

select * from employee where first_name like '%an%';

33. Fetch employees whose last name starts with 'S'.

select * from employee where last_name like 'S%';

34. Fetch employees whose first name has exactly five characters.

select * from employee where char_length(first_name)=5;

35. Fetch employees whose first name has 'a' as the second character.

select * from employee where first_name like '_a%';

36. Fetch employees whose last name contains exactly six characters.

select * from employee where char_length(last_name)=6;


Part 7: BINARY LIKE Operator
37. Fetch employees whose first name starts with uppercase 'A' using BINARY LIKE.

select * from employee where binary first_name like 'A%';

38. Fetch employees whose first name starts with lowercase 'a' using BINARY LIKE.


select * from employee where binary first_name like 'a%';

39. Fetch employees whose last name is exactly 'Sharma' using BINARY LIKE.


select * from employee where binary last_name like 'Sharma';

40. Fetch employees whose last name is exactly 'sharma' using BINARY LIKE.

select * from employee where binary last_name like 'Sharma';


Part 8: Date Functions
Use YEAR(), MONTH() and DAY().
41. Fetch employees born in the year 1995.


42. Fetch employees born in the year 2000.
select * from employee where year(dob)=2000;

43. Fetch employees born in March.
select * from employee where month(dob)=3;

44. Fetch employees born in December.
select * from employee where month(dob)=12;

45. Fetch employees born on the 15th day of any month.
select * from employee where day(dob)=15;

46. Fetch employees born in the year 1995 and month 5.
select * from employee where year(dob)=1995 and month(dob)=5;

47. Display employee names along with their birth year.
select concat(first_name,' ',last_name) as Name , year(dob) as Birth_year from employee;

48. Display employee names along with their birth month.
select concat(first_name,' ',last_name) as Name , month(dob) as Birth_month from employee;

49. Display employee names along with their birth day.
select concat(first_name,' ',last_name) as Name , day(dob) as Birth_day from employee;

50. Display employee names and calculate their current age using DOB.
SELECT
    CONCAT(first_name, ' ', last_name) AS Name,
    TIMESTAMPDIFF(YEAR, dob, CURDATE()) AS age
FROM employee;


Part 9: Aggregate Functions
Use MAX(), MIN(), SUM(), AVG() and COUNT().
51. Find the maximum salary.
select max(salary) from employee;

52. Find the minimum salary.
select min(salary) from employee;

53. Calculate the total salary of all employees.
select sum(salary) from employee;

54. Calculate the average salary.
select avg(salary) from employee;

55. Count the total number of employees.
select count(salary) from employee;

56. Count the total number of male employees.
select count(salary) as Total_num_of_employee from employee where gender='Male';

57. Count the total number of female employees.
select count(salary) as Total_num_of_employee from employee where gender='Female';

58. Find the maximum DOB.
select max(dob) from employee;

59. Find the minimum DOB.
select min(dob) from employee;

60. Count employees whose salary is greater than 50000.
select count(salary) as Total_num_of_employee from employee where salary=50000;

61. Display the full name of every employee using CONCAT().
select concat(first_name,' ',last_name) as Full_name from employee;

62. Display full name separated by a hyphen using CONCAT_WS().
select concat_ws(' ',first_name,last_name) as Full_name from employee;

63. Display all first names in uppercase.
select upper(first_name) from employee;

64. Display all last names in lowercase.
select lower(last_name) from employee;

65. Find the length of each employee's first name using LENGTH().
select first_name, length(first_name) as length from employee;

66. Find the number of characters in each first name using CHAR_LENGTH().
select first_name, char_length(first_name) as length from employee;

67. Extract the first three characters of every first name.
select left(first_name,3) as first_three_char from employee;

68. Extract the last two characters of every last name.
select right(last_name,2) as last_two_char from employee;

69. Display the first character of each employee's first name.
select left(first_name,1) as first_char from employee;

70. Display the last character of each employee's last name.
select right(last_name,1) as first_char from employee;

71. Replace the letter 'a' with '@' in every first name.
SELECT REPLACE(first_name, 'a', '@') AS modified_name FROM employee;

72. Reverse all employee first names.
SELECT reverse(first_name) AS reverse_name FROM employee;

73. Find the position of character 'a' in each first name using INSTR().
select instr(first_name,'a') as position from employee;

74. Find the position of substring 'ar' in each first name using LOCATE().
select locate(first_name,'ar') as position from employee;

75. Display each first name repeated three times.
select repeat(first_name,3) from employee;

76. Display first names with a total width of 10 characters using LPAD().
select lpad(first_name,10,'*') from employee;

77. Display first names with a total width of 10 characters using RPAD().
select rpad(first_name,10,'*') from employee;

78. Find the ASCII value of the first character of each employee's first name.
select ascii(first_name) from employee;

79. Display the full name in uppercase and lowercase.
select upper(concat(first_name,' ',last_name)) as Upper_full_Name,lower(concat(first_name,' ',last_name)) as lower_full_Name from employee;

80. Display first name and last name with their respective character lengths.
select first_name,char_length(first_name), last_name , char_length(last_name) from employee;


Part 11: Practical Mixed Queries
These questions combine multiple SQL concepts.
81. Fetch female employees whose salary is between 40000 and 70000.
select * from employee where gender='Female' and salary between 40000 and 70000;

82. Fetch employees born between 1995 and 2000.
select * from employee where year(dob) between 1995 and 2000;

83. Fetch employees whose first name starts with 'A' and salary is greater than 40000.
select * from employee where first_name like 'A%' and salary>40000;

84. Fetch employees born in March or August.
select * from employee where month(dob)=3 or month(dob)=8;

85. Fetch employees whose first name contains 'a' and gender is Male.
select * from employee where first_name like '%a%' and gender='Male';

86. Display the full name and salary of the highest-paid employee.
select concat(first_name,' ',last_name) as full_name ,salary from employee where salary = (select max(salary) from employee);

87. Display employees whose salary is greater than the average salary.
select concat(first_name,' ',last_name) as full_name ,salary from employee where salary > (select avg(salary) from employee);

88. Fetch employees whose first name has more than five characters.
select * from employee where char_length(first_name)>5;

89. Display the full name and age of employees born before 1995.
SELECT
    CONCAT(first_name, ' ', last_name) AS full_name,
    TIMESTAMPDIFF(YEAR, dob, CURDATE()) AS age
FROM employee
WHERE YEAR(dob) < 1995;


90. Find the total salary of male and female employees separately.
select gender,sum(salary) as total_salary from employee group by gender;


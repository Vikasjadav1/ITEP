from mysql.connector import Error
from src.db.db_config import pool
from src.model.employee import Employee

class EmployeeDAO:
    @staticmethod
    def update(employee):
        try:
            with pool.get_connection() as con:
                with con.cursor() as cursor:
                    sql = """
                        UPDATE employee
                        SET name = %s, age = %s, salary = %s
                        WHERE id = %s
                    """
                    cursor.execute(sql, (employee.name, employee.age,
                                        employee.salary, employee.id))
                    con.commit()

                    return cursor.rowcount > 0

        except Error as e:
            print(e)
            return False
    @staticmethod
    def delete(id):
        try:
            with pool.get_connection() as con:
                with con.cursor() as cursor:
                    sql = "DELETE FROM employee WHERE id = %s"
                    cursor.execute(sql, (id,))
                    con.commit()

                    return cursor.rowcount > 0

        except Error as e:
            print(e)
            return False


    def fetch_all():
        employee_list = []
        try:
            with pool.get_connection() as con:
                with con.cursor() as cursor:
                    sql = "select * from employee"
                    cursor.execute(sql)
                    rows = cursor.fetchall()
                    for row in rows:
                        id = row[0]
                        name = row[1]
                        age = row[2]
                        salary = row[3]
                        emp = Employee(id=id,name=name,age=age,salary=salary)
                        employee_list.append(emp)
                    return employee_list    
        except Error as e:
            print(e)
            return []

    def insert(employee):
        try:
            with pool.get_connection() as con:
                with con.cursor() as cursor:
                    sql="insert into employee(name,age,salary) values(%s,%s,%s)"
                    cursor.execute(sql,(employee.name,employee.age,employee.salary))
                    con.commit()
                    return True

        except Error as e:
            con.rollback()
            return False
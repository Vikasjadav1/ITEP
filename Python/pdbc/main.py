import mysql.connector
connection=None
cursor = None
try:
    connection=mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="Vikas@123",
        database="pdbc"
    )

    if connection.is_connected():
        cursor=connection.cursor()
        sql="insert into user(name,age,contact) values('vikas',22,'9630******')"
        cursor.execute(sql)
        connection.commit()
        print("operation successfull...")

except mysql.connector.Error as e:
    if connection is not None and connection.is_connected():
        connection.rollback()

finally:
    if connection is not None and connection.is_connected():
        cursor.close()
        connection.close()


import mysql.connector


def create_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Vikas@123",
            database="b20_command_center"
        )

        if connection.is_connected():
            print("Database connected successfully!")

        return connection

    except mysql.connector.Error as e:
        print("Database connection failed:", e)
        return None

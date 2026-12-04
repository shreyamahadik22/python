import mysql.connector
from mysql.connector import Error

connection  =None
cursor =None

try:
    connection = mysql.connector.connect(
            host = "localhost",
            user ="root",
            password ="root",
            database ="university_db"
    )
    if connection.is_connected():
        cursor = connection.cursor()


except Error as e:
    print("Error occured:",e)        

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()
        print("Database connection is close.")
import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Simran.c@123",
    database="Simran_db"
)

mycursor = mydb.cursor()
mycursor.execute("SELECT DATABASE()")
print("Current DB:", mycursor.fetchone())

sql = "INSERT INTO CUSTOMERS (name, Address) VALUES (%s, %s)"
values = ("simran", "Mumbai")
values = ("geeta", "una")
values = ("reeta", "up")

mycursor.execute(sql, values)
mydb.commit()

print(mycursor.rowcount, "record inserted")

mycursor.execute("SELECT * FROM CUSTOMERS")
for row in mycursor.fetchall():
    print(row)

    sql = "DELETE FROM CUSTOMERS WHERE id = %s"
value = (1)


sql = "UPDATE CUSTOMERS SET Address = %s WHERE name = %s"
values = ("Delhi", "simran")

mycursor.execute(sql, values)
mydb.commit()

print(mycursor.rowcount, "record updated")


mycursor.execute("SELECT * FROM CUSTOMERS")
for row in mycursor.fetchall():
    print(row)
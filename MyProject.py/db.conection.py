import mysql.connector

con=mysql.connector.connect(
    host="localhost",
    username="root",
    password="root",
    database="school_db"
)


#if con.is_connected():
#    print("db connected....!")
#else:
#    print("db not connected...!")


cur = con.cursor()
cur.execute(
    "INSERT INTO students_demo (name, city) VALUES (%s, %s)",
    ("Rohan", "Pune")
)
con.commit()
print("inserted successfully!")

cur.close()
con.close()

import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="test_db",
    port=8080
)

cursor = db.cursor()

print("Все строки:")
cursor.execute("SELECT * FROM users")
for row in cursor.fetchall():
    print(row)

print("\nОдна строка:")
cursor.execute("SELECT * FROM users WHERE id = 1")
print(cursor.fetchone())

print("\nДобавление:")
cursor.execute("INSERT INTO users (name, age) VALUES (%s, %s)", ("Mansur", 16))
db.commit()

print("\nУдаление:")
cursor.execute("DELETE FROM users WHERE id = %s", (1,))
db.commit()

cursor.close()
db.close()
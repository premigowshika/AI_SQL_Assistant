import sqlite3

conn = sqlite3.connect("sample.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS MEMBER (
    MEMBER_ID INTEGER PRIMARY KEY,
    MEMBER_NAME TEXT,
    AGE INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS DEPENDENT (
    DEPENDENT_ID INTEGER PRIMARY KEY,
    MEMBER_ID INTEGER,
    DEPENDENT_NAME TEXT
)
""")

cursor.execute("DELETE FROM MEMBER")
cursor.execute("DELETE FROM DEPENDENT")

cursor.execute("INSERT INTO MEMBER VALUES (1,'John',35)")
cursor.execute("INSERT INTO MEMBER VALUES (2,'David',40)")

cursor.execute("INSERT INTO DEPENDENT VALUES (101,1,'Mary')")
cursor.execute("INSERT INTO DEPENDENT VALUES (102,1,'Peter')")
cursor.execute("INSERT INTO DEPENDENT VALUES (103,2,'Sam')")

conn.commit()
conn.close()

print("Database created successfully!")
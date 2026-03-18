import sqlite3
from Employee import Employee
conn = sqlite3.connect('employee.db')
cur = conn.cursor() #interact with the DB

# ----- Make an employee table -----

# cur.execute("""CREATE TABLE employees (
# first TEXT,
# last TEXT,
# salary REAL
# )""")

# ----- Insert some data into the employee table - manually -----
# cur.execute("INSERT INTO employees VALUES ('Steven', 'Dickson', 76000)")

# ----- Insert some data into the employee table - with classes -----
emp_1 = Employee('John', 'Doe', 34500)
emp_2 = Employee('Jane', 'Doey', 44500)
emp_3 = Employee('Adam', 'Bing', 64500)
cur.execute("INSERT INTO employees VALUES (:first, :last, :pay)",
            {'first':emp_3.fname,
             'last': emp_3.lname,
             'pay': emp_3.pay
             } )
conn.commit()


# ----- See if the data was added -----
cur.execute(""" SELECT "first", "last" FROM "employees"; """)
print(cur.fetchall())
cur.execute(""" SELECT "first" FROM "employees" WHERE "first" = :first; """, {'first':"Steven"})
print(cur.fetchall())




conn.commit() #update/add to the DB
conn.close()
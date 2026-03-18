import sqlite3
from Employee import Employee

def insert_employee(emp):
    #context manager
    with conn:
        cur.execute("INSERT INTO employees VALUES (:first, :last, :pay)",
                    {'first': emp.fname,
                     'last': emp.lname,
                     'pay': emp.pay
                     })

def get_employee_name(lastname):
    cur.execute(""" SELECT * FROM "employees" WHERE "last" = :last; """, {'last': lastname})
    return cur.fetchall()

def update_pay(firstname, lastname, salary):
    with conn:
        cur.execute(""" UPDATE "employees" SET "salary" = :salary WHERE "first" = :first AND "last" = :last """,
                    {'salary': salary,
                     'first': firstname,
                     'last': lastname})

def remove_employee(emp):
    with conn:
        cur.execute(""" DELETE from "employees" WHERE "first" = :first AND "last" = :last """,
                    {'first': emp.fname,
                     'last': emp.lname})



conn = sqlite3.connect('employee.db')
cur = conn.cursor() #interact with the DB

# ----- Insert some data into the employee table - with classes -----
emp_1 = Employee('Chucky', 'Clown', 24500)
emp_2 = Employee('Ada', 'Lovelace', 54500)
emp_3 = Employee('Brave', 'Browser', 57500)

# insert_employee(emp_1)
# insert_employee(emp_2)
# insert_employee(emp_3)

find = get_employee_name("Lovelace")
print(find)

update = update_pay("Chucky","Clown", 34500)

conn.close()
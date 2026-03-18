import sqlite3

"""
define a connection and a cursor
connection - link to a db
cursor - interact with a db
"""

connection = sqlite3.connect('store_transactions.db') #name the db and create it
cursor = connection.cursor()


# Enable foreign key enforcement (must be set per connection)
cursor.execute("PRAGMA foreign_keys = ON;")


"""
Create a store table
Datatypes and keys
"""

make_store = """
CREATE TABLE IF NOT EXISTS 
stores(
store_id INTEGER PRIMARY KEY, 
location TEXT);
"""

cursor.execute(make_store)

"""
Create a purchases table
"""

make_purchase = """
CREATE TABLE IF NOT EXISTS
purchases(
purchase_id INTEGER PRIMARY KEY, 
store_id INTEGER, 
total_cost FLOAT, 
FOREIGN KEY(store_id) REFERENCES stores(store_id)
);
"""

cursor.execute(make_purchase)

"""
Add some data to the table...
Use of a place holder (?) after the value --> prevents SQL injection
"""
cursor.execute("INSERT INTO stores(location) VALUES (?);", ("New York",))
cursor.execute("INSERT INTO stores(location) VALUES (?);", ("Salem",))


#add purchases to an existing store in the database
cursor.execute("SELECT store_id FROM stores WHERE location = ?", ("New York",))
ny_store_id = cursor.fetchone()[0]

cursor.execute("INSERT INTO purchases(store_id, total_cost) VALUES (?,?);",
               (ny_store_id, 20.99)
               )

cursor.execute("SELECT store_id FROM stores WHERE location = ?", ("Salem",))
salem_store_id = cursor.fetchone()[0]

cursor.execute("INSERT INTO purchases(store_id, total_cost) VALUES (?,?);",
               (salem_store_id, 8.98))

connection.commit()

""" Get results"""
cursor.execute("SELECT * FROM purchases")
results = cursor.fetchall()
print(results)
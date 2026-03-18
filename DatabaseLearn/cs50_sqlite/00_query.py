import sqlite3

connection = sqlite3.connect('longlist.db') #name the db and create it
cursor = connection.cursor()


"""Get all titles"""
cursor.execute(""" SELECT "title" FROM "longlist" """)
all_titles = cursor.fetchall()
for row in all_titles:
    print(f"Title: {row[0]}")


"""Get all titles and authors"""
cursor.execute("SELECT title, author FROM 'longlist' ")
results = cursor.fetchall()

for row in results:
    print(f"Book: {row[0]} | Author: {row[1]}")

print("\n\n")
"""Use of the limit keyword"""
cursor.execute(""" SELECT "title" from "longlist" LIMIT 10; """)
limit_results = cursor.fetchall()
for row in limit_results:
    print(f"Title: {row[0]}")


print("\n\n")

"""Use of the WHERE command for asking questions of data"""
cursor.execute(""" SELECT "title", "author" FROM "longlist" WHERE "year" = 2023; """)
where_year_results = cursor.fetchall()
for row in where_year_results:
    print(f"Title - {row[0]} |  Author - {row[1]}")

print("\n\n")
"""Conditionals"""
cursor.execute(""" 
SELECT "title", "author" FROM "longlist" WHERE "year" = 2022 OR "year" = 2023;
""")

conditional_results = cursor.fetchall()
for row in conditional_results:
    print(f"Title - {row[0]}  |  Author {row[1]}")

connection.close()


import mysql.connector

try:
    conn = mysql.connector.connect(
        host='127.0.0.1',
        user='root',
        password='root123',
        database  = 'indigo'
    )

    mycursor = conn.cursor()

    print("Connection established")

except Exception as e:
    print("Error:", e)

## Create a database on the db server
mycursor.execute("Create database indigo")
conn.commit()

#  create a table

# airport --  > airport_id , code , name

mycursor.execute("""
    create TABLE airport(
    airport_id INTEGER PRIMARY KEY,
    code varchar(10) NOT NULL,
    city VARCHAR(10) NOT NULL ,
    name varchar(255) not null
)
""")
conn.commit()

# Insert daata to the table

mycursor.execute("""
INSERT INTO airport values
(1,'DEL','New Delhi'  ,'IGIA'),
(2,'CCU' , 'Kolkata' ,'NSCA'),
(3,'BOM', 'Mumbai' ,'CSMA')
""")
conn.commit()

# ## Search / Retrive
mycursor.execute("Select * from airport where airport_id > 1")
data = mycursor.fetchall()
print(data)

for i in data:
    print(i[3])


## update
mycursor.execute("""
UPDATE airport
set city ='Bombay'
    where airport_id = 3
""")
conn.commit()

mycursor.execute("Select * from airport")
data = mycursor.fetchall()
print(data)

## delete
mycursor.execute("DELETE from airport where airport_id = 3")
conn.commit()


mycursor.execute("Select * from airport")
data = mycursor.fetchall()
print(data)
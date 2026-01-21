import pymysql

conn=pymysql.connect(
    host="localhost", # localhost->desktop
    user="root",
    password="Agnes@2002",
    database="database1"
    )
cur=conn.cursor() # cursor initialized in cur
# creating table called employee
# making a query
#sql="create table employee1(id int primary key,name varchar(20),salary int)"
# sql="insert into employee1 values(1,'alice',5000)"
# sql="insert into employee1 values(2,'annie',2000)"
# sql="insert into employee1 values(3,'alex',30000
# sql="insert into employee1 values(4,'alvin',40000)"
sql="select * from employee1"

cur.execute(sql) # executing cursor

# fectchall - gets database in form of nested tuple with all rows
        # row=cur.fetchall()
        # print(row)
        # for i in row:
        #     print(i)
        #     print(i[0],i[1],i[2])
# fetchone()- prints first row in the bd in the form of a tuple
        # row=cur.fetchone()
        # print(row)
# fetchmany(2)- fetches first 2 rows
        # row=cur.fetchmany(2)
        # print(row)
# committing connection
conn.commit()
conn.close()




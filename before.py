#import and connect
import mysql.connector as pym
mycon=pym.connect(host="localhost",username="root",password="")
cur=mycon.cursor()

#check connection
if mycon.is_connected():
    print("connection established")
else:
    print("oh nooooooooooooooooooooooooooo")

#create database
q="create database if not exists qb"
cur.execute(q)
mycon.commit()
q="use qb"
cur.execute(q)
print("database qb created")

#create acc table
q="create table if not exists acc(\
                    name varchar(40),\
                    institution varchar(50),\
                    subject varchar(30),\
                    username varchar(25) primary key,\
                    password varchar(25) not null,\
                    phno int\
                    )"
cur.execute(q)
mycon.commit()
print("table acc created")

#create info table
q="create table if not exists info (\
                    sno int primary key,\
                    class char(7),\
                    sub varchar(30),\
                    lesson varchar(30),\
                    file varchar(30)\
                    )"
cur.execute(q)
mycon.commit()
print("table info created")

#add details into info table
q="insert into info values\
    (1,'class12','computers','python basics','qb//basic.txt'),\
    (2,'class12','computers','functions','qb//functions.txt'),\
    (3,'class12','computers','excemptions','qb//except.txt'),\
    (4,'class12','computers','text files','qb//txt.txt'),\
    (5,'class12','computers','csv files','qb//csv.txt'),\
    (6,'class12','computers','binary files','qb//dat.txt')\
    "
cur.execute(q)
mycon.commit()
print("table info added with data")
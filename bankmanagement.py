"""import mysql.connector
eventdb=mysql.connector.connect(host='localhost',user='root',password='root')
mycursor=eventdb.cursor()
mycursor.execute('create database SBI_Bank')
print("DB created")
eventdb.commit()
eventdb.close()"""
"""import mysql.connector
eventdb=mysql.connector.connect(host='localhost',user='root',password='root',database='SBI_Bank')
mycursor=eventdb.cursor()
mycursor.execute('create table customer_details(F_name varchar(25),l_name varchar(25),age int(2),ph_no varchar(10),email_id varchar(25),aadhar varchar(12),dob varchar(10),Address varchar(50))')
print("Table is created..")
eventdb.commit()
eventdb.close()"""
"""import mysql.connector
eventdb=mysql.connector.connect(host='localhost',user='root',password='root',database='SBI_Bank')
mycursor=eventdb.cursor()
print("BANK CUSTOMER DETAILS")
f_name=input("enter the FirstName:")
l_name=input("enter the LastName:")
age=int(input("enter the Age:"))
ph_no=input("Enter your PhoneNumber:")
email=input("Enter the Email_Id:")
aadhar_no=input("Enter the AadharNumber:")
dob=input("Enter the DateOfBirth:")
address=input("enter the Address:")
sql='insert into customer_details(F_name,l_name,age,ph_no,email_id,aadhar,dob,Address) values(%s,%s,%s,%s,%s,%s,%s,%s)'
values=(f_name,l_name,age,ph_no,email,aadhar_no,dob,address)
mycursor.execute(sql,values)
print(mycursor.rowcount,"Record Inserted..!")
eventdb.commit()
eventdb.close()"""
"""import mysql.connector
eventdb=mysql.connector.connect(host='localhost',user='root',password='root',database='SBI_Bank')
mycursor=eventdb.cursor()
mycursor.execute('create table staff_details(emp_id varchar(25),emp_fname varchar(25),emp_lname varchar(25),ph_no varchar(10),email_id varchar(25),designation varchar(25),place varchar(20),salary varchar(25))')
print("Table is created..")
eventdb.commit()
eventdb.close()"""
"""import mysql.connector
eventdb=mysql.connector.connect(host="localhost",user="root",password="root",database='SBI_Bank')
mycursor=eventdb.cursor()
mycursor.execute('select * from customer_details')
rows=mycursor.fetchall()
for row in rows:
    print(row)
eventdb.commit()
eventdb.close()"""
"""import mysql.connector
eventdb=mysql.connector.connect(host="localhost",user="root",password="root",database='SBI_Bank')
mycursor=eventdb.cursor()
mycursor.execute('select * from customer_details where F_name="nithish"')
rows=mycursor.fetchall()
for row in rows:
    print(row)
eventdb.commit()
eventdb.close()"""
"""import mysql.connector
eventdb=mysql.connector.connect(host='localhost',user='root',password='root',database='SBI_Bank')
mycursor=eventdb.cursor()
print("BANK STAFF DETAILS")
emp_id=input("enter the EmployeeID:")
emp_fname=input("Enter the EmployeeFirstName:")
emp_lname=input("Enter the EmployeeLastName:")
emp_ph_no=input("Enter your PhoneNumber:")
email=input("Enter the Email_Id:")
designation=input("Enter the Designation:")
place=input("Enter the Place:")
salary=input("Enter the Salary:")
sql='insert into staff_details(emp_id,emp_fname,emp_lname,ph_no,email_id,designation,place,salary) values(%s,%s,%s,%s,%s,%s,%s,%s)'
values=(emp_id,emp_fname,emp_lname,emp_ph_no,email,designation,place,salary)
mycursor.execute(sql,values)
print(mycursor.rowcount,"Record Inserted..!")
eventdb.commit()
eventdb.close()"""


"""import mysql.connector
eventdb=mysql.connector.connect(host="localhost",user="root",password="root",database='SBI_Bank')
mycursor=eventdb.cursor()
mycursor.execute('delete from customer_details where dob="16-06-2003" ')
print(mycursor.rowcount,"record is deleted")
eventdb.commit()
eventdb.close()"""


"""import mysql.connector
eventdb=mysql.connector.connect(host="localhost",user="root",password="root",database='SBI_Bank')
mycursor=eventdb.cursor()
mycursor.execute('delete from staff_details where emp_lname="b" ')
print(mycursor.rowcount,"record is deleted")
eventdb.commit()"""
eventdb.close()


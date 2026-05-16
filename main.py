from tkinter import *

import sqlite3
#Function for adding students
def add_student():
    #Create Window
    window = Toplevel()
    #Name window
    window.title('Add Student')
    window.geometry('400x400')
    
#Name label and input box
    Label(window, text="Student Name").pack()
    name_entry = Entry(window)
    name_entry.pack()

    #Course label and input box
    Label(window, text="Course").pack()
    course_entry = Entry(window)
    course_entry.pack()

    #Year label and input box
    Label(window, text='Year').pack()
    year_entry = Entry(window)
    year_entry.pack()

    #Total fee label and input box
    Label(window, text='Total Fee').pack()
    fee_entry = Entry(window)
    fee_entry.pack()

        #Function for saving students
    def save_student():
    #Get values from user
        name = name_entry.get()
        course = course_entry.get()
        year = year_entry.get()
        fee = fee_entry.get()

        print(name, course, year, fee)

        if name == "" or course =="" or year =="" or fee =="":
            print("PLEASE FILL ALL FIELDS")
            return
        
         #Connect to db
        connection = sqlite3.connect("fees.db")
        cursor = connection.cursor()

        #Insert data into table
        cursor.execute("""
            INSERT INTO students(name, course, year, total_fee)
                VALUES(?, ?, ?, ?)
                """, (name, course, year, fee))
    
            #Save changes
        connection.commit()
        connection.close()

            #Print message
        print('STUDENT ADDED SUCCESSFULLY')

             #Create save button
    Button(
        window,
        text = 'Save Student',
        width=20,
        height=2,
        command=save_student).pack(pady=10)


#Function for viewing students
def view_students():
    
    #Create window
    window = Toplevel()
    #Name window
    window.title('View Students')
    window.geometry('500x400')

    #Text area
    text_area = Text(window, width=60, height=20)
    text_area.pack()

    #Connect to db
    connection = sqlite3.connect('fees.db')
    cursor = connection.cursor()

    #Get all students
    cursor.execute("SELECT * FROM students")

    #Store records
    records = cursor.fetchall()
    print(records)

    for record in records:

        #Display student info
        text_area.insert(
            END,
            f"ID: {record[0]}\n"
            f"Name:{record[1]}\n"
            f"Course:{record[2]}\n"
            f"Year:{record[3]}\n"
            f"Fee:{record[4]}\n")
        
        text_area.insert(
            END,
            "--------------------\n"
        )
#Close db connection
    connection.close()

def record_payment():

    window = Toplevel()

    window.title('Record Payment')
    window.geometry('400x300')

    #Student ID
    Label(window, text='Student ID').pack()

    student_id_entry = Entry(window)
    student_id_entry.pack()

    Label(window,text="Amount Paid").pack()
    amount_entry = Entry(window)
    amount_entry.pack()

    #Function for saving payments
    def save_payment():

        student_id = student_id_entry.get()
        amount = amount_entry.get()

        connection = sqlite3.connect('fees.db')
        cursor = connection.cursor()

        cursor.execute("""
        INSERT INTO payments(student_id, amount_paid)
        VALUES(?, ?)
        """, (student_id, amount))
        connection.commit()
        connection.close()

        print("PAYMENTS RECORDED SUCCESSFULLY")

    #Save Button
    Button(
        window,
        text = 'Save Payment',
        width=20,
        height=2,
        command=save_payment).pack(pady=20)

def check_balance():

    window = Toplevel()

    window.title('Check Balance')
    window.geometry('400x400')

    #student id
    Label(window,text='Student ID').pack()
    
    student_id_entry = Entry(window)
    student_id_entry.pack()

    #Result Label
    result_label = Label(window, text="")
    result_label.pack(pady=20)

#Function calculating the balance
    def calculate_balance():

        student_id = student_id_entry.get()

        connection = sqlite3.connect("fees.db")
        cursor = connection.cursor()

        #Get total fee
        cursor.execute("""
            SELECT total_fee FROM students WHERE student_id = ?
            """, (student_id,))
        
        fee_result = cursor.fetchone()

        #Get every payment
        cursor.execute("""
        SELECT SUM(amount_paid) FROM payments
        WHERE student_id = ?
        """, (student_id,))

        payment_result = cursor.fetchone()

        connection.close()

        if fee_result is None:

            result_label.config(
                text="STUDENT NOT FOUND"
            )
        else:

            total_fee = fee_result[0]

            if payment_result[0] is None:
                total_paid = 0
            else:
                total_paid = payment_result[0]

            balance = total_fee - total_paid

            result_label.config(
                text=f"Outstanding Balance:{balance}"
            )

        #Check Balance Button
    Button(
        window,
        text='Check Balance',
        command=calculate_balance
        ).pack(pady=20)
#Function for searching for a student
def search_student():

    window = Toplevel()

    window.title("SEARCH STUDENT")
    window.geometry('400x400')

    #Student ID
    Label(
        window,
        text="Enter Student ID").pack()
    
    student_id_entry = Entry(window)
    student_id_entry.pack()
    #Display results
    result_area = Text(window, width=40, height=10)
    result_area.pack(pady=20)
    
    def find_student():

        student_id = student_id_entry.get()

        connection = sqlite3.connect('fees.db')
        cursor = connection.cursor()

        cursor.execute("""
        SELECT * FROM students WHERE student_id = ?
        """, (student_id,))

        record = cursor.fetchone()

        result_area.delete(1.0, END)

        if record:

            result_area.insert(
                END,
                f"ID:{record[0]}\n"
                f"Name:{record[1]}\n"
                f"Course:{record[2]}\n"
                f"Year:{record[3]}\n"
                f"Fee:{record[4]}"
            )
        else:
            result_area.insert(
                END,
                "STUDENT NOT FOUND"
            )
        connection.close()

    #Create search button
    Button(
        window,
        text='Search',
        command=find_student
    ).pack()

#Function for deleting a student record
def delete_student():

    window = Toplevel()
    window.title("DELETE STUDENT")
    window.geometry('400x400')

    #Student id entry
    Label(
        window,
        text='Enter Student ID'
    ).pack()

    student_id_entry = Entry(window)
    student_id_entry.pack()

    #Result label
    result_label = Label(window, text="")
    result_label.pack(pady=20)

    #Function for deleting
    def remove_student():

        student_id = student_id_entry.get()

        connection = sqlite3.connect("fees.db")
        cursor = connection.cursor()

        #Delete payments
        cursor.execute("""
        DELETE FROM payments WHERE student_id = ?
        """, (student_id,))

        #Delete student
        cursor.execute("""
        DELETE FROM students WHERE student_id = ?
        """, (student_id,))

        connection.commit()
        connection.close()

        #Message displayed
        result_label.config(
            text='STUDENT DELETED SUCCESSFULLY'
        )

    #Delete btn
    Button(
        window,
        text="Delete Student",
        command=remove_student
    ).pack(pady=20)

root = Tk()

root.title("FEE MANAGEMENT SYSTEM")
root.geometry('500x500')

title = Label(
    root,
    text="FEE MANAGEMENT SYSTEM",
    font=('Times New Roman', 18, 'bold')
)
title.pack(pady=20)

#Create add button
Button(
    root,
    text = 'Add Student',
    width = 20,
    height = 2,
    command=add_student).pack(pady=10)

#Create view button
Button(
    root,
    text = 'View Students',
    width = 20,
    height = 2,
    command = view_students).pack(pady=10)

#Create Record Payment Button
Button(
    root,
    text='Record Payment',
    width=20,
    height=2,
    command=record_payment).pack(pady=10)

#Create a Checking balance button
Button(
    root,
    text='Check Balance',
    width=20,
    height=2,
    command=check_balance).pack(pady=10)

#Create search button
Button(
    root,
    text='Search Student',
    width=20,
    height=2,
    command=search_student).pack(pady=10)

#Create delete button
Button(
    root,
    text="Delete Student",
    width=20,
    height=2,
    command=delete_student
).pack(pady=10)

#Create Exit button
Button(
    root,
    text='Exit',
    width=20,
    height=2,
    command=root.destroy).pack(pady=10)

#Keep windows running
root.mainloop()
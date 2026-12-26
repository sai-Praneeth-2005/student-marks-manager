import sqlite3

db = sqlite3.connect("students.db")
db.execute("""CREATE TABLE IF NOT EXISTS students (
    roll TEXT PRIMARY KEY,
    name TEXT,
    marks INTEGER
)""")

while True:
    choice = input("\n1. Add  2. View  3. Exit  4. Search  5. Update  6. Delete: ")

    if choice == "1":
        roll = input("Roll number: ")
        name = input("Name: ")
        marks = int(input("Marks: "))
        try:
            db.execute("INSERT INTO students VALUES (?, ?, ?)", (roll, name, marks))
            db.commit()
            print("Saved")
        except sqlite3.IntegrityError:
            print("That roll number already exists")
    elif choice == "2":
        for row in db.execute("SELECT * FROM students"):
            print(row)
    elif choice == "3":
        break
    elif choice == "4":
        roll = input("Roll number to search: ")
        row = db.execute("SELECT * FROM students WHERE roll = ?", (roll,)).fetchone()
        if row:
            print(row)
        else:
            print("Student not found")
    elif choice == "5":
        roll = input("Roll number: ")
        marks = int(input("New marks: "))
        result = db.execute("UPDATE students SET marks = ? WHERE roll = ?", (marks, roll))
        db.commit()
        if result.rowcount:
            print("Updated")
        else:
            print("Student not found")
    elif choice == "6":
        roll = input("Roll number to delete: ")
        result = db.execute("DELETE FROM students WHERE roll = ?", (roll,))
        db.commit()
        if result.rowcount:
            print("Deleted")
        else:
            print("Student not found")

db.close()
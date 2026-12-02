import sqlite3

DB = "results.db"

def db():
    c = sqlite3.connect(DB)
    c.execute("""CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        roll TEXT UNIQUE, name TEXT,
        ban INTEGER, eng INTEGER, math INTEGER, sci INTEGER,
        total INTEGER, avg REAL, gpa REAL, grade TEXT
    )""")
    c.commit()
    return c

def calc(avg):
    if avg >= 80: return 5.0, "A+"
    if avg >= 70: return 4.0, "A"
    if avg >= 60: return 3.5, "A-"
    if avg >= 50: return 3.0, "B"
    if avg >= 40: return 2.0, "C"
    if avg >= 33: return 1.0, "D"
    return 0.0, "F"

def add_stu():
    roll = input("Roll: ").strip()
    name = input("Name: ").strip()
    try:
        m = [int(input(s + " (0-100): ")) for s in ["Bangla", "English", "Math", "Science"]]
    except ValueError:
        print("Enter numbers only!")
        return
    if any(x < 0 or x > 100 for x in m):
        print("Marks must be 0 to 100!")
        return
    tot = sum(m)
    avg = round(tot / 4, 2)
    gpa, grd = (0.0, "F") if any(x < 33 for x in m) else calc(avg)
    c = db()
    try:
        c.execute("INSERT INTO students (roll,name,ban,eng,math,sci,total,avg,gpa,grade) VALUES (?,?,?,?,?,?,?,?,?,?)",
                  (roll, name, m[0], m[1], m[2], m[3], tot, avg, gpa, grd))
        c.commit()
        print(f"Saved! Total: {tot}/400 | GPA: {gpa:.2f} | Grade: {grd}")
    except sqlite3.IntegrityError:
        print("Roll already exists!")
    finally:
        c.close()

def view_all():
    c = db()
    rows = c.execute("SELECT roll, name, total, avg, gpa, grade FROM students ORDER BY roll").fetchall()
    c.close()
    if not rows:
        print("No records found.")
        return
    for r in rows:
        print(f"Roll: {r[0]} | {r[1]} | Total: {r[2]}/400 | Avg: {r[3]} | GPA: {r[4]:.2f} | {r[5]}")

def search_stu():
    roll = input("Search Roll: ").strip()
    c = db()
    r = c.execute("SELECT roll, name, ban, eng, math, sci, total, avg, gpa, grade FROM students WHERE roll=?", (roll,)).fetchone()
    c.close()
    if not r:
        print("Not found.")
        return
    print(f"Roll: {r[0]} | Name: {r[1]} | Ban:{r[2]} Eng:{r[3]} Math:{r[4]} Sci:{r[5]} | Total:{r[6]}/400 | GPA:{r[8]:.2f} ({r[9]})")

def del_stu():
    roll = input("Delete Roll: ").strip()
    c = db()
    cur = c.execute("DELETE FROM students WHERE roll=?", (roll,))
    c.commit()
    n = cur.rowcount
    c.close()
    print("Deleted." if n else "Roll not found.")

def menu():
    db()
    while True:
        print("\n=== Students Result Management System ===")
        print("1. Add Student Result")
        print("2. View All Results")
        print("3. Search by Roll")
        print("4. Delete by Roll")
        print("5. Exit")
        ch = input("Choice (1-5): ").strip()
        if ch == "1": add_stu()
        elif ch == "2": view_all()
        elif ch == "3": search_stu()
        elif ch == "4": del_stu()
        elif ch == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    menu()

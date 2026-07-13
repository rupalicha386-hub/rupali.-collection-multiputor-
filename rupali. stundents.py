


#PROJECT
# student data organizer

students ={}

def add_student():
    sid = input("student id:")
    name = input("name:")
    age = input("age:")
    grade = input("grade:")
    dob = input("dob:")
    subjects = input ("subjects (comma separated): ").split(",")

    students[sid] = {"name": name,"age":age,"grade":grade,"dob":dob,"subjects":subjects}
    print("student added!")

def display():
    if not students:
        print("no records found")
    else:
        for sid, data in students. items():
            print("\nstudent id:",sid)
            for key, value in data. items():
                if key == "subject":
                    print(key,":", ",".joint(value))
                else:
                    print(key, ":", value)
def update():
    sid = input("enter students id: ")
    if sid in students:
        students[sid]["name"] = input("new name:")
        print("updated successfully")
    else:
        print("student not found")
        

def delete():
    sid = input("enter student id:")
    if sid in students:
        del students[sid]
        print("deleted successfully")
    else:
        print("student not found")

def subject():
    s = set()
    for data in students.values():
        for sub in data ["subject"]:
            s.add(sub.strip())
        print("subject offered:",s)


while True:
    print("\n===== student data organizer ===== ")
    print("1. add student")
    print("2. display all student")
    print("3. update student")
    print("4. delete student")
    print("5. display subjects offered")
    print("6. exit")

    ch = input("enter choice:")

    if ch == "1":
        add_student()
    elif ch == "2":
        display()
    elif ch == "3":
        update()
    elif ch == "4":
        delete()
    elif ch == "5":
        subject()
    elif ch == "6":
        print("thank you ")
        break
    else:
        print("invalid choice")

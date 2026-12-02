import tkinter as tk

root = tk.Tk()
root.title("Student Manager")
root.configure(bg="#f3e5f5")
root.iconbitmap("iconmanager.ico") # Icon was added 

title = tk.Label(root, text="Student Manager", font=("Arial", 20, "bold"), bg="#4a148c", fg="white", pady=10)
title.pack(fill="x")

FILENAME = "studentMarks.txt"

students = []

def is_number(text):
    if text == "":
        return False
    for character in text:
        if character not in "0123456789":
            return False
    return True

def coursework(s):
    return s[2] + s[3] + s[4]

def total(s):
    return coursework(s) + s[5]

def percentage(s):
    return total(s) / 160 * 100

def grade(s):
    p = percentage(s)
    if p >= 70:
        return "A"
    if p >= 60:
        return "B"
    if p >= 50:
        return "C"
    if p >= 40:
        return "D"
    return "F"

def sort_value(s, field):
    if field == "name":
        return s[1].lower()
    if field == "number":
        return s[0]
    return percentage(s)

def sort_students(field, going_up):
    copy = students[:]
    for i in range(len(copy)):
        for j in range(len(copy) - 1 - i):
            a = sort_value(copy[j], field)
            b = sort_value(copy[j + 1], field)
            swap = False
            if going_up and a > b:
                swap = True
            if not going_up and a < b:
                swap = True
            if swap:
                temp = copy[j]
                copy[j] = copy[j + 1]
                copy[j + 1] = temp
    return copy

def load_file():
    try:
        file = open(FILENAME)
    except FileNotFoundError:
        return False

    lines = file.read().split("\n")
    file.close()

    for line in lines[1:]:
        p = line.split(",")
        if len(p) != 6:
            continue
        good = True
        for i in [0, 2, 3, 4, 5]:
            if not is_number(p[i].strip()):
                good = False
        if good:
            students.append([int(p[0]), p[1].strip(), int(p[2]), int(p[3]), int(p[4]), int(p[5])])
    return True

def save_file():
    file = open(FILENAME, "w")
    file.write(str(len(students)) + "\n")
    for s in students:
        file.write(str(s[0]) + "," + s[1] + "," + str(s[2]) + "," + str(s[3]) + "," + str(s[4]) + "," + str(s[5]) + "\n")
    file.close()

def message(text):
    sort_frame.pack_forget()
    output.delete("1.0", tk.END)
    output.insert(tk.END, text)

def show_student(s):
    output.insert(tk.END, "Name: " + s[1] + "\n")
    output.insert(tk.END, "Number: " + str(s[0]) + "\n")
    output.insert(tk.END, "Coursework: " + str(coursework(s)) + "/60\n")
    output.insert(tk.END, "Exam: " + str(s[5]) + "/100\n")
    output.insert(tk.END, "Percentage: " + str(round(percentage(s), 1)) + "%\n")
    output.insert(tk.END, "Grade: " + grade(s) + "\n\n")

def show_list(list_of_students):
    if len(list_of_students) == 0:
        message("There are no student records.")
        return

    message("")
    add_up = 0
    for s in list_of_students:
        show_student(s)
        add_up = add_up + percentage(s)

    output.insert(tk.END, "Number of students: " + str(len(list_of_students)) + "\n")
    output.insert(tk.END, "Average percentage: " + str(round(add_up / len(list_of_students), 1)) + "%\n")

def find_student():
    text = search_box.get().strip().lower()
    if text == "":
        message("Type a student name or number in the search box first.")
        return None
    for s in students:
        if text == s[1].lower() or text == str(s[0]):
            return s
    message("No student found.")
    return None

def code_is_used(code, ignore_student):
    for s in students:
        if s[0] == code and s is not ignore_student:
            return True
    return False

def read_boxes(ignore_student):
    for i in [0, 2, 3, 4, 5]:
        if not is_number(boxes[i].get().strip()):
            message("Code and marks must be whole numbers (0 or more).")
            return None

    code = int(boxes[0].get().strip())
    name = boxes[1].get().strip()
    m1 = int(boxes[2].get().strip())
    m2 = int(boxes[3].get().strip())
    m3 = int(boxes[4].get().strip())
    exam = int(boxes[5].get().strip())

    if code < 1000 or code > 9999:
        message("Code must be between 1000 and 9999.")
        return None
    if code_is_used(code, ignore_student):
        message("That code is already used by another student.")
        return None
    if name == "" or "," in name:
        message("Name must not be empty and must not contain a comma.")
        return None
    if m1 > 20 or m2 > 20 or m3 > 20:
        message("Each coursework mark must be between 0 and 20.")
        return None
    if exam > 100:
        message("Exam mark must be between 0 and 100.")
        return None

    return [code, name, m1, m2, m3, exam]

def view_all():
    show_list(students)

def view_one():
    s = find_student()
    if s != None:
        message("")
        show_student(s)

def highest():
    if len(students) == 0:
        message("There are no student records.")
        return
    best = total(students[0])
    for s in students:
        if total(s) > best:
            best = total(s)
    message("")
    for s in students:
        if total(s) == best:
            show_student(s)

def lowest():
    if len(students) == 0:
        message("There are no student records.")
        return
    worst = total(students[0])
    for s in students:
        if total(s) < worst:
            worst = total(s)
    message("")
    for s in students:
        if total(s) == worst:
            show_student(s)

def show_sort_options():
    sort_frame.pack(fill="x", pady=(10, 0), before=details_frame)

def open_sort_options():
    message("Choose how to sort, then click the Sort button.")
    show_sort_options()

def sort_records():
    field = sort_field.get()
    order = sort_order.get()
    show_list(sort_students(field, order == "ascending"))
    output.insert(tk.END, "\nSorted by " + field + " (" + order + ").")
    show_sort_options()

def add_student():
    new = read_boxes(None)
    if new != None:
        students.append(new)
        save_file()
        view_all()
        output.insert(tk.END, "\nStudent added.")

def delete_student():
    s = find_student()
    if s != None:
        students.remove(s)
        save_file()
        view_all()
        output.insert(tk.END, "\nStudent deleted.")

def update_student():
    s = find_student()
    if s != None:
        new = read_boxes(s)
        if new != None:
            students[students.index(s)] = new
            save_file()
            view_all()
            output.insert(tk.END, "\nStudent updated.")

def make_button(text, command):
    button = tk.Button(sidebar, text=text, command=command, width=22, pady=4,
                       bg="#7b1fa2", fg="white", activebackground="#ab47bc", activeforeground="white",
                       font=("Arial", 10), relief="flat")
    button.pack(padx=10, pady=4)

body = tk.Frame(root, bg="#f3e5f5")
body.pack(fill="both", expand=True)

sidebar = tk.Frame(body, bg="#4a148c")
sidebar.pack(side="left", fill="y")

tk.Label(sidebar, text="MENU", font=("Arial", 12, "bold"), bg="#4a148c", fg="white", pady=10).pack()

make_button("1. View all records", view_all)
make_button("2. View one record", view_one)
make_button("3. Highest total score", highest)
make_button("4. Lowest total score", lowest)
make_button("5. Sort records", open_sort_options)
make_button("6. Add a record", add_student)
make_button("7. Delete a record", delete_student)
make_button("8. Update a record", update_student)

content = tk.Frame(body, bg="#f3e5f5")
content.pack(side="left", fill="both", expand=True, padx=10, pady=10)

search_frame = tk.LabelFrame(content, text=" Search (name or number) ", bg="#f3e5f5", fg="#4a148c", font=("Arial", 10, "bold"), padx=8, pady=8)
search_frame.pack(fill="x")

search_box = tk.Entry(search_frame, width=30)
search_box.pack(anchor="w")

sort_field = tk.StringVar(value="name")
sort_order = tk.StringVar(value="ascending")

def make_radio(text, variable, value, row, column):
    radio = tk.Radiobutton(sort_frame, text=text, variable=variable, value=value,
                           bg="#f3e5f5", fg="#4a148c", activebackground="#f3e5f5", activeforeground="#4a148c",
                           selectcolor="white", font=("Arial", 10))
    radio.grid(row=row, column=column, sticky="w", padx=6)

sort_frame = tk.LabelFrame(content, text=" Sort options ", bg="#f3e5f5", fg="#4a148c", font=("Arial", 10, "bold"), padx=8, pady=8)

tk.Label(sort_frame, text="Sort by:", bg="#f3e5f5", fg="#4a148c").grid(row=0, column=0, sticky="w")
make_radio("Name", sort_field, "name", 0, 1)
make_radio("Number", sort_field, "number", 0, 2)
make_radio("Percentage", sort_field, "percentage", 0, 3)

tk.Label(sort_frame, text="Order:", bg="#f3e5f5", fg="#4a148c").grid(row=1, column=0, sticky="w")
make_radio("Ascending", sort_order, "ascending", 1, 1)
make_radio("Descending", sort_order, "descending", 1, 2)

sort_button = tk.Button(sort_frame, text="Sort", command=sort_records, width=10,
                        bg="#7b1fa2", fg="white", activebackground="#ab47bc", activeforeground="white",
                        font=("Arial", 10), relief="flat")
sort_button.grid(row=0, column=4, rowspan=2, padx=20)

details_frame = tk.LabelFrame(content, text=" Student details (for add / update) ", bg="#f3e5f5", fg="#4a148c", font=("Arial", 10, "bold"), padx=8, pady=8)
details_frame.pack(fill="x", pady=10)

boxes = []
count = 0
for label in ["Code", "Name", "Coursework 1", "Coursework 2", "Coursework 3", "Exam"]:
    row = count // 3
    column = (count % 3) * 2
    tk.Label(details_frame, text=label, bg="#f3e5f5", fg="#4a148c").grid(row=row, column=column, sticky="e", padx=(8, 4), pady=4)
    box = tk.Entry(details_frame, width=14)
    box.grid(row=row, column=column + 1, pady=4)
    boxes.append(box)
    count = count + 1

results_frame = tk.Frame(content, bg="#f3e5f5")
results_frame.pack(fill="both", expand=True)

scrollbar = tk.Scrollbar(results_frame)
scrollbar.pack(side="right", fill="y")

output = tk.Text(results_frame, width=70, height=18, font=("Courier", 11), bg="white", fg="#4a148c",
                 yscrollcommand=scrollbar.set, padx=8, pady=8)
output.pack(side="left", fill="both", expand=True)
scrollbar.config(command=output.yview)

if load_file():
    view_all()
else:
    message("Could not find " + FILENAME + ".\nPut it in the same folder you run this program from.")

root.mainloop()
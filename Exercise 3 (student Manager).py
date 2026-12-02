import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Student Manager")
root.configure(bg="#f3e5f5")
root.minsize(1000, 600)

root.iconbitmap("iconmanager.ico") # Icon was added 

title_bar = tk.Frame(root, bg="#4a148c", pady=10)
title_bar.pack(fill="x")
tk.Label(title_bar, text="Student Manager", font=("Arial", 22, "bold"), bg="#4a148c", fg="white").pack(anchor="w", padx=20)
tk.Label(title_bar, text="View, search, sort and manage student marks and grades", font=("Arial", 10), bg="#4a148c", fg="#ce93d8").pack(anchor="w", padx=20)

status = tk.Label(root, text="Ready", anchor="w", font=("Arial", 10), bg="#4a148c", fg="white", padx=12, pady=6)
status.pack(side="bottom", fill="x")

FILENAME = "studentMarks.txt"

students = []

pending_delete = [None]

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
    status.config(text=text, fg="white")

def warning(text):
    status.config(text=text, fg="#ffab91")

def start_action():
    sort_frame.pack_forget()
    pending_delete[0] = None

def clear_boxes():
    search_box.delete(0, tk.END)
    for box in boxes:
        box.delete(0, tk.END)

def fill_boxes(s):
    clear_boxes()
    search_box.insert(0, str(s[0]))
    for i in range(6):
        boxes[i].insert(0, str(s[i]))

def on_row_select(event):
    chosen = table.selection()
    if len(chosen) == 0:
        return
    values = table.item(chosen[0], "values")
    for s in students:
        if str(s[0]) == str(values[1]):
            fill_boxes(s)
            status.config(text="Selected " + s[1] + ". Edit the boxes and press 8 to update, or press 7 to delete.", fg="white")

def live_search(event): #Help used from AI
    pending_delete[0] = None
    text = search_box.get().strip().lower()
    matches = []
    for s in students:
        if text in s[1].lower() or text in str(s[0]):
            matches.append(s)
    fill_table(matches, "Showing " + str(len(matches)) + " of " + str(len(students)) + " students")

def clear_all():
    start_action()
    clear_boxes()
    view_all()
    message("Boxes cleared.")

def update_cards():
    card_students.config(text=str(len(students)))
    if len(students) == 0:
        card_average.config(text="-")
        card_top.config(text="-")
        return
    add_up = 0
    best = students[0]
    for s in students:
        add_up = add_up + percentage(s)
        if percentage(s) > percentage(best):
            best = s
    card_average.config(text=str(round(add_up / len(students), 1)) + "%")
    card_top.config(text=str(round(percentage(best), 1)) + "%")

def fill_table(list_of_students, summary_text):
    for row in table.get_children():
        table.delete(row)
    for s in list_of_students:
        table.insert("", "end", values=(s[1], s[0], str(coursework(s)) + "/60", str(s[5]) + "/100",
                                        str(round(percentage(s), 1)) + "%", grade(s)), tags=(grade(s),))
    summary.config(text=summary_text)

def show_list(list_of_students):
    if len(list_of_students) == 0:
        fill_table([], "There are no student records.")
        return
    add_up = 0
    for s in list_of_students:
        add_up = add_up + percentage(s)
    fill_table(list_of_students, "Number of students: " + str(len(list_of_students)) + "      Average percentage: " + str(round(add_up / len(list_of_students), 1)) + "%")

def find_student():
    text = search_box.get().strip().lower()
    if text == "":
        warning("Type a student name or number in the search box first.")
        return None
    for s in students:
        if text == s[1].lower() or text == str(s[0]):
            return s
    matches = []
    for s in students:
        if text in s[1].lower() or text in str(s[0]):
            matches.append(s)
    if len(matches) == 1:
        return matches[0]
    if len(matches) > 1:
        warning("More than one student matches. Type more of the name or pick one from the table.")
        return None
    warning("No student found.")
    return None

def code_is_used(code, ignore_student):
    for s in students:
        if s[0] == code and s is not ignore_student:
            return True
    return False

def read_boxes(ignore_student):
    for i in [0, 2, 3, 4, 5]:
        if not is_number(boxes[i].get().strip()):
            warning("Code and marks must be whole numbers (0 or more).")
            return None

    code = int(boxes[0].get().strip())
    name = boxes[1].get().strip()
    m1 = int(boxes[2].get().strip())
    m2 = int(boxes[3].get().strip())
    m3 = int(boxes[4].get().strip())
    exam = int(boxes[5].get().strip())

    if code < 1000 or code > 9999:
        warning("Code must be between 1000 and 9999.")
        return None
    if code_is_used(code, ignore_student):
        warning("That code is already used by another student.")
        return None
    if name == "" or "," in name:
        warning("Name must not be empty and must not contain a comma.")
        return None
    if m1 > 20 or m2 > 20 or m3 > 20:
        warning("Each coursework mark must be between 0 and 20.")
        return None
    if exam > 100:
        warning("Exam mark must be between 0 and 100.")
        return None

    return [code, name, m1, m2, m3, exam]

def view_all():
    start_action()
    show_list(students)
    message("Showing all student records.")

def view_one():
    start_action()
    s = find_student()
    if s != None:
        fill_table([s], "Showing 1 of " + str(len(students)) + " students")
        message("Record found for " + s[1] + ".")

def highest():
    start_action()
    if len(students) == 0:
        warning("There are no student records.")
        return
    best = total(students[0])
    for s in students:
        if total(s) > best:
            best = total(s)
    winners = []
    for s in students:
        if total(s) == best:
            winners.append(s)
    fill_table(winners, "Highest total score: " + str(best) + "/160")
    message("Showing the student with the highest total score.")

def lowest():
    start_action()
    if len(students) == 0:
        warning("There are no student records.")
        return
    worst = total(students[0])
    for s in students:
        if total(s) < worst:
            worst = total(s)
    losers = []
    for s in students:
        if total(s) == worst:
            losers.append(s)
    fill_table(losers, "Lowest total score: " + str(worst) + "/160")
    message("Showing the student with the lowest total score.")

def show_sort_options():
    sort_frame.pack(fill="x", pady=(10, 0), before=table_frame)

def open_sort_options():
    start_action()
    message("Choose how to sort, then click the Sort button.")
    show_sort_options()

def sort_records():
    field = sort_field.get()
    order = sort_order.get()
    show_list(sort_students(field, order == "ascending"))
    message("Sorted by " + field + " (" + order + ").")
    show_sort_options()

def add_student():
    start_action()
    new = read_boxes(None)
    if new != None:
        students.append(new)
        save_file()
        clear_boxes()
        view_all()
        update_cards()
        message("Student added.")

def delete_student():
    sort_frame.pack_forget()
    s = find_student()
    if s == None:
        pending_delete[0] = None
        return
    if pending_delete[0] is not s:
        pending_delete[0] = s
        warning("Click Delete again to confirm deleting " + s[1] + ".")
        return
    pending_delete[0] = None
    students.remove(s)
    save_file()
    clear_boxes()
    view_all()
    update_cards()
    message("Student deleted.")

def update_student():
    start_action()
    s = find_student()
    if s != None:
        new = read_boxes(s)
        if new != None:
            students[students.index(s)] = new
            save_file()
            clear_boxes()
            view_all()
            update_cards()
            message("Student updated.")

def on_enter(event):
    event.widget.config(bg="#ab47bc")

def on_leave(event):
    event.widget.config(bg="#7b1fa2")

def make_button(text, command):
    button = tk.Button(sidebar, text=text, command=command, width=22, pady=6,
                       bg="#7b1fa2", fg="white", activebackground="#ab47bc", activeforeground="white",
                       font=("Arial", 10), relief="flat", cursor="hand2")
    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)
    button.pack(padx=12, pady=4)

def make_card(caption, column):
    card = tk.Frame(cards_frame, bg="white", padx=16, pady=10, highlightbackground="#ce93d8", highlightthickness=1)
    card.grid(row=0, column=column, sticky="ew", padx=(0, 10))
    value = tk.Label(card, text="0", font=("Arial", 20, "bold"), bg="white", fg="#4a148c")
    value.pack(anchor="w")
    tk.Label(card, text=caption, font=("Arial", 9), bg="white", fg="#7b1fa2").pack(anchor="w")
    return value

def make_radio(text, variable, value, row, column):
    radio = tk.Radiobutton(sort_frame, text=text, variable=variable, value=value,
                           bg="#f3e5f5", fg="#4a148c", activebackground="#f3e5f5", activeforeground="#4a148c",
                           selectcolor="white", font=("Arial", 10))
    radio.grid(row=row, column=column, sticky="w", padx=6)

style = ttk.Style()
style.theme_use("clam")
style.configure("Treeview", background="white", fieldbackground="white", foreground="#311b92",
                rowheight=28, font=("Arial", 10), borderwidth=0)
style.configure("Treeview.Heading", background="#7b1fa2", foreground="white",
                font=("Arial", 10, "bold"), relief="flat", padding=6)
style.map("Treeview", background=[("selected", "#ce93d8")], foreground=[("selected", "#311b92")])
style.map("Treeview.Heading", background=[("active", "#ab47bc")])

body = tk.Frame(root, bg="#f3e5f5")
body.pack(fill="both", expand=True)

sidebar = tk.Frame(body, bg="#4a148c")
sidebar.pack(side="left", fill="y")

tk.Label(sidebar, text="MENU", font=("Arial", 12, "bold"), bg="#4a148c", fg="white", pady=12).pack()

make_button("1. View all records", view_all)
make_button("2. View one record", view_one)
make_button("3. Highest total score", highest)
make_button("4. Lowest total score", lowest)
make_button("5. Sort records", open_sort_options)
make_button("6. Add a record", add_student)
make_button("7. Delete a record", delete_student)
make_button("8. Update a record", update_student)

content = tk.Frame(body, bg="#f3e5f5")
content.pack(side="left", fill="both", expand=True, padx=15, pady=15)

cards_frame = tk.Frame(content, bg="#f3e5f5")
cards_frame.pack(fill="x")
cards_frame.columnconfigure(0, weight=1)
cards_frame.columnconfigure(1, weight=1)
cards_frame.columnconfigure(2, weight=1)

card_students = make_card("Students in class", 0)
card_average = make_card("Class average", 1)
card_top = make_card("Top score", 2)

form_row = tk.Frame(content, bg="#f3e5f5")
form_row.pack(fill="x", pady=(12, 0))

search_frame = tk.LabelFrame(form_row, text=" Search ", bg="#f3e5f5", fg="#4a148c", font=("Arial", 10, "bold"), padx=10, pady=8)
search_frame.pack(side="left", fill="y")

tk.Label(search_frame, text="Type to filter the table", bg="#f3e5f5", fg="#4a148c").pack(anchor="w")
search_box = tk.Entry(search_frame, width=22, font=("Arial", 10))
search_box.pack(pady=(2, 0))

clear_button = tk.Button(search_frame, text="Clear boxes", command=clear_all, pady=2,
                         bg="#7b1fa2", fg="white", activebackground="#ab47bc", activeforeground="white",
                         font=("Arial", 10), relief="flat", cursor="hand2")
clear_button.bind("<Enter>", on_enter)
clear_button.bind("<Leave>", on_leave)
clear_button.pack(fill="x", pady=(8, 0))

details_frame = tk.LabelFrame(form_row, text=" Student details (for add / update) ", bg="#f3e5f5", fg="#4a148c", font=("Arial", 10, "bold"), padx=10, pady=8)
details_frame.pack(side="left", fill="both", expand=True, padx=(12, 0))

boxes = []
count = 0
for label in ["Code", "Name", "Coursework 1", "Coursework 2", "Coursework 3", "Exam"]:
    row = count // 3
    column = (count % 3) * 2
    tk.Label(details_frame, text=label, bg="#f3e5f5", fg="#4a148c").grid(row=row, column=column, sticky="e", padx=(8, 4), pady=4)
    box = tk.Entry(details_frame, width=12, font=("Arial", 10))
    box.grid(row=row, column=column + 1, pady=4)
    boxes.append(box)
    count = count + 1

sort_field = tk.StringVar(value="name")
sort_order = tk.StringVar(value="ascending")

sort_frame = tk.LabelFrame(content, text=" Sort options ", bg="#f3e5f5", fg="#4a148c", font=("Arial", 10, "bold"), padx=10, pady=8)

tk.Label(sort_frame, text="Sort by:", bg="#f3e5f5", fg="#4a148c").grid(row=0, column=0, sticky="w")
make_radio("Name", sort_field, "name", 0, 1)
make_radio("Number", sort_field, "number", 0, 2)
make_radio("Percentage", sort_field, "percentage", 0, 3)

tk.Label(sort_frame, text="Order:", bg="#f3e5f5", fg="#4a148c").grid(row=1, column=0, sticky="w")
make_radio("Ascending", sort_order, "ascending", 1, 1)
make_radio("Descending", sort_order, "descending", 1, 2)

sort_button = tk.Button(sort_frame, text="Sort", command=sort_records, width=10, pady=4,
                        bg="#7b1fa2", fg="white", activebackground="#ab47bc", activeforeground="white",
                        font=("Arial", 10), relief="flat", cursor="hand2")
sort_button.bind("<Enter>", on_enter)
sort_button.bind("<Leave>", on_leave)
sort_button.grid(row=0, column=4, rowspan=2, padx=20)

summary = tk.Label(content, text="", anchor="w", font=("Arial", 10, "bold"), bg="#f3e5f5", fg="#4a148c")
summary.pack(side="bottom", fill="x", pady=(8, 0))

table_frame = tk.Frame(content, bg="#f3e5f5")
table_frame.pack(fill="both", expand=True, pady=(12, 0))

column_ids = ["name", "number", "coursework", "exam", "percentage", "grade"]
column_names = ["Student Name", "Student Number", "Coursework", "Exam", "Percentage", "Grade"]
column_widths = [210, 120, 110, 90, 100, 70]

table = ttk.Treeview(table_frame, columns=column_ids, show="headings", height=9) #Help used from AI
for i in range(6):
    table.heading(column_ids[i], text=column_names[i])
    if i == 0:
        table.column(column_ids[i], width=column_widths[i], anchor="w")
    else:
        table.column(column_ids[i], width=column_widths[i], anchor="center")

table.bind("<<TreeviewSelect>>", on_row_select)
search_box.bind("<KeyRelease>", live_search)

table.tag_configure("A", background="#e8f5e9")
table.tag_configure("B", background="#e3f2fd")
table.tag_configure("C", background="#fffde7")
table.tag_configure("D", background="#fff3e0")
table.tag_configure("F", background="#ffebee")

scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=table.yview) #Help used from AI
table.configure(yscrollcommand=scrollbar.set)
scrollbar.pack(side="right", fill="y")
table.pack(side="left", fill="both", expand=True)

if load_file():
    view_all()
    update_cards()
    message("Loaded " + str(len(students)) + " students from " + FILENAME + ".")
else:
    update_cards()
    warning("Could not find " + FILENAME + ". Put it in the same folder you run this program from.")

root.mainloop()
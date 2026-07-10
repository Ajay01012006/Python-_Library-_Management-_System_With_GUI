import tkinter as tk
from tkinter import messagebox

# ---------------- Student Class ----------------
class Student:
    def __init__(self):
        self.books = ["Python", "Java", "C++", "Data Science", "SQL", "C"]

student = Student()

# ---------------- Window ----------------
root = tk.Tk()
root.title("Library Management System")
root.geometry("700x700")

# ---------------- Main Frame ----------------
frame = tk.Frame(root, bg="lightblue", padx=20, pady=20)
frame.pack(fill="both", expand=True)

# ---------------- Title ----------------
title = tk.Label(
    frame,
    text="Library Management System",
    font=("Arial", 18, "bold"),
    bg="lightblue"
)
title.pack(pady=10)

# ---------------- Text Box ----------------
text = tk.Text(frame, width=40, height=10)
text.pack(pady=10)
#-----------------text entry----------------
entry = tk.Entry(frame, width=30)
entry.pack(pady=5)

# ---------------- Display Function ----------------
def display_books():
    text.delete("1.0", tk.END)
    for book in student.books:
        text.insert(tk.END, book + "\n")
#----------------Add Book----------------
def add_book():
    book = entry.get()

    if book != "":
        student.books.append(book)
        text.insert(tk.END, f"\n'{book}' Added Successfully")
        entry.delete(0, tk.END)
# ----------------------Remove Book -----------------

def remove_book():
    book = entry.get()
    if book in student.books:
        student.books.remove(book)
        text.insert(tk.END, f"\n'{book}' Removed Successfully")
    else:
        text.insert(tk.END, "Book Not Found")
    entry.delete(0, tk.END)
    display_books()

#-----------------------Search Book ------------------
def search_book():
    book = entry.get()
    if book in student.books:
        text.insert(tk.END, f"\n'{book}' is Available")
    else:
        text.insert(tk.END, f"\n'{book}' is Not Available")
    entry.delete(0, tk.END)

#----------------------Issue Book ------------------------
def issue_book():
    book = entry.get()
    if book in student.books:
        student.books.remove(book)
        text.insert(tk.END, f"\n'{book}' Issued Successfully")
    else:
        text.insert(tk.END, "Book Not Available")
    entry.delete(0, tk.END)
    display_books()

#---------------------------Return Book ---------------------

def return_book():
    book = entry.get()
    if book:
        student.books.append(book)
        text.insert(tk.END, f"\n'{book}' Returned Successfully")
    entry.delete(0, tk.END)
    display_books()

# ---------------- Buttons ----------------
btn_display = tk.Button(frame, text="Display Books", command=display_books)
btn_display.pack(pady=5)

btn_issue = tk.Button(frame, text="Issue Book",command=issue_book)
btn_issue.pack(pady=5)

btn_return = tk.Button(frame, text="Return Book",command=return_book)
btn_return.pack(pady=5)

btn_add = tk.Button(frame, text="Add Book" , command=add_book)
btn_add.pack(pady=5)

btn_remove = tk.Button(frame, text="Remove Book",command=remove_book)
btn_remove.pack(pady=5)

btn_search = tk.Button(frame, text="Search Book",command=search_book)
btn_search.pack(pady=5)

# ---------------- Run Window ----------------
root.mainloop()
import sqlite3
import tkinter as tk

conn = sqlite3.connect("students.db")
cursor = conn.cursor()
cursor.execute(
    """create table if not exists users(
    id integer primary key autoincrement,
    name text,
    age text,
    password text
    )
    """
)

conn.commit()

root = tk.Tk() # window creation
root.geometry("500x400")
root.title("My registration")

register_frame = tk.Frame(root)

nameLabel = tk.Label(register_frame, text="name")
nameLabel.pack()

ageLabel = tk.Label(register_frame, text="age")
ageLabel.pack()

passwordLabel= tk.Label(register_frame, text="password")
passwordLabel.pack()

register_frame.pack()
conn.close()
root.mainloop()
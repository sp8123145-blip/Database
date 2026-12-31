import sqlite3
import tkinter as tk

conn = sqlite3.connect("login.db")
cursor = conn.cursor()

cursor.execute(
    """
    Create table if not exists users(
        id integer Primary Key autoincrement,
        name text,
        password text
        )
        """
)


conn.commit()

root = tk.Tk() #window creation
root.geometry("500x400")
root.title("Login Page")

register_frame = tk.Frame(root)
register_frame.pack()

nameLabel = tk.Label(register_frame,text = "name")
nameLabel.pack()

nameEntry = tk.Entry(register_frame)
nameEntry.pack()

passwordLabel= tk.Label(register_frame, text ="password")
passwordLabel.pack()

passwordEntry = tk.Entry(register_frame)
passwordEntry.pack()

register_frame.pack()
conn.close()
root.mainloop()

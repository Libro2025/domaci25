import re
import tkinter as tk

root = tk.Tk()
root.geometry('1024x720')
root.title("My window")

root.configure(bg="#fff")

tk.Label(root,
         text="What's going on :)",
         font=("Arial", 16),
         fg="#f00",
         bg="#fff"
 ).pack()

# Button
def on_click():
    email = email_entry.get()
    password = password_entry.get()
    pattern = r'[A-Za-z0-9]+@[\w]+\.[\w]+'

    if re.match(pattern, email) is None:
        print('Enter valid email!')

    if email == 'admin@admin.com' and password == '123456':
        tk.Label(text="It's good for ya to be here :)", font=("Arial", 16), fg="#000", bg="#fff").pack(pady=10)
    else:
        raise ValueError('Email or password is wrong!')

tk.Button(root,
          text="Sign in",
          font=("Arial", 16),
          bg="blue",
          fg="#fff",
          command=on_click
).pack(pady=15)



# Entry
#text_entry = tk.Entry(root, width=50)
#text_entry.pack()

password_entry = tk.Entry(root, width=50)
password_entry.pack(pady="10")

email_entry = tk.Entry(root, width=50)
email_entry.pack()

root.mainloop()
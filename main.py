import re
import tkinter as tk

root = tk.Tk()
root.geometry('1024x720')
root.title("My window")

light_bg = "#fff"
dark_bg = "#000"
background_color = light_bg

root.configure(bg=background_color)

tk.Label(root,
         text="What's going on :)",
         font=("Arial", 16),
         fg="#f00",
         bg="#fff"
 ).pack()

# Sign in Button
def on_click():
    email = email_entry.get()
    password = password_entry.get()
    pattern = r'[A-Za-z0-9]+@[\w]+\.[\w]+'

    if re.match(pattern, email) is None:
        print('Enter valid email!')
        return

    if email == 'admin@admin.com' and password == '123456':
        tk.Label(text="It's good for ya to be here :)", font=("Arial", 16), fg="#000", bg="#fff").pack(pady=10)
    else:
        raise ValueError('Email or password is wrong!')

tk.Button(root,
          text="Sign in",
          font=("Arial", 16),
          bg="#394047",
          fg="#fff",
          command=on_click
).pack(pady=15)

# Dark Mode Button
def dark_mode_bg():
    global background_color

    if background_color == light_bg:
        background_color = dark_bg
    else:
        background_color = light_bg

    root.configure(bg=background_color)

tk.Button(root,
          text="Dark Mode",
          font=("Arial", 16),
          bg="#1C1E1F",
          fg="#fff",
          command=dark_mode_bg
).pack(pady=15)



# Entry
#text_entry = tk.Entry(root, width=50)
#text_entry.pack()

email_label = tk.Label(root, text="Email:")
email_label.pack()

email_entry = tk.Entry(root, width=50)
email_entry.pack(pady=(0, 10))

password_label = tk.Label(root, text="Password:")
password_label.pack()

password_entry = tk.Entry(root, width=50, show="*")
password_entry.pack(pady=(0, 10))

root.mainloop()
from tkinter import *
from tkinter import messagebox

#Register Window
def open_regwin():
    reg_win = Toplevel(root)
    reg_win.title("Registration Form")
    reg_win.geometry("400x400")
    reg_win.resizable(False, False)
    reg_win.grab_set() #make it a modal

    Label(reg_win, text= "Registration Form", font=("Arial", 16, "bold")).pack(pady=10)

    Label(reg_win, text= "Username").pack(pady=5)
    entry_reg_uname = Entry(reg_win, width=30)
    entry_reg_uname.pack()

    Label(reg_win, text="Email").pack(pady=5)
    entry_reg_email = Entry(reg_win, width=30)
    entry_reg_email.pack()

    Label(reg_win, text="Password").pack(pady=5)
    entry_reg_password = Entry(reg_win, width=30, show="*")
    entry_reg_password.pack()

    Label(reg_win, text="Confirm Password").pack(pady=5)
    entry_reg_cpassword = Entry(reg_win, width=30, show="*")
    entry_reg_cpassword.pack()

    def register():
        username = entry_reg_uname.get()
        email = entry_reg_email.get()
        password = entry_reg_password.get()
        cpass = entry_reg_cpassword.get()
        
        if username == "" or email == "" or password == "" or cpass == "":
            messagebox.showerror("Error", "All fields are required")
            entry_reg_uname.delete(0, END)
            entry_reg_email.delete(0, END)
            entry_reg_password.delete(0, END)
            entry_reg_cpassword.delete(0, END)
            entry_reg_uname.focus_set()
            return
        
        if password != cpass:
            messagebox.showerror("Error", "Passwords do not match")
            entry_reg_password.delete(0, END)
            entry_reg_cpassword.delete(0, END)
            entry_reg_password.focus_set()
            return
        
        try:
            with open("user.txt", "r") as file:
                for line in file:
                    stored_uname, stored_email, stored_pass = line.strip().split(", ")

                    if username == stored_uname:
                        messagebox.showerror("Error", "Username already existing.")
                        entry_reg_uname.delete(0, END)
                        entry_reg_email.delete(0, END)
                        entry_reg_password.delete(0, END)
                        entry_reg_cpassword.delete(0, END)
                        entry_reg_uname.focus_set()
                        return

                    if email == stored_email:
                        messagebox.showerror("Error", "Email already existing.")
                        entry_reg_email.delete(0, END)
                        entry_reg_password.delete(0, END)
                        entry_reg_cpassword.delete(0, END)
                        entry_reg_email.focus_set()
                        return        
        except FileNotFoundError:
            pass

        with open("user.txt", "a") as file:
            file.write(f"{username}, {email}, {password}\n")
        
        messagebox.showinfo("Success", "Registration Successful!")
        reg_win.destroy()

    Button(reg_win, text="Register", width=15, bg="green", fg="white", command=register).pack(pady=10)

def login():
    username = entry_uname_login.get()
    password = entry_login_password.get()

    if username == "" or password == "":
        messagebox.showerror("Error", "All fields are required")
        return
    
    try:
        with open("user.txt", "r") as file:
            for line in file:
                stored_uname, stored_email, stored_pass = line.strip().split(", ")

                if username == stored_uname and password == stored_pass:
                        messagebox.showinfo("Success", "Login Successful")
                        #home_page(username)
                        return

        messagebox.showerror("Error", "Details does not match")
        entry_uname_login.delete(0, END)
        entry_login_password.delete(0, END)


                
    except FileNotFoundError:
        messagebox.showerror("Error", "No data found")

#Log in page
root = Tk()
root.title("Login page")
root.geometry("400x350")
root.resizable(False, False)

Label(root, text= "Login Form", font=("Arial", 16, "bold")).pack(pady=10)

Label(root, text= "Username").pack(pady=5)
entry_uname_login = Entry(root, width=30)
entry_uname_login.pack()

Label(root, text="Password").pack(pady=5)
entry_login_password = Entry(root, width=30, show="*")
entry_login_password.pack()

Button(root, text="Login", width=15, bg="green", fg="white", command=login).pack(pady=10)

Button(root, text="Register", width=15, bg="blue", fg="white", command=open_regwin).pack()

root.mainloop()

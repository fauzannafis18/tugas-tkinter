import tkinter as tk
from tkinter import ttk, messagebox

def login(UserP, PassP):
    try:
        username = UserP.get()
        password = int(PassP.get())
        # validasi login
        if username == "fauzan" and password == 9999:
            messagebox.showinfo("Login Sukses", "Login Berhasil!")
        else: # menampilkan jika gagal
            messagebox.showerror("Login Gagal", "username harus teks")
    except ValueError:
        messagebox.showerror("Login Gagal", "Password harus berupa angka.")
    except ValueError:
        messagebox.showerror("Login Gagal", "Login Gagal")
        return
# windows utama
root = tk.Tk()
root.title("Login gacor")
root.geometry("200x300")

UserP = tk.StringVar()
PassP = tk.StringVar()

inputFrame = ttk.LabelFrame(root, text="Login boyy")
inputFrame.pack(padx=10, pady=10, fill="x")

ttk.Label(inputFrame, text="Username :").grid(row=0, column=0, padx=5, pady=5, sticky="w")
ttk.Entry(inputFrame, textvariable=UserP, width=50).grid(row=0, column=1, padx=5, pady=5, sticky="w")

ttk.Label(inputFrame, text="Password :").grid(row=1, column=0, padx=5, pady=5, sticky="w")
ttk.Entry(inputFrame, textvariable=PassP, width=50).grid(row=1, column=1, padx=5, pady=5, sticky="w")

ttk.Button(inputFrame, text="Login", command= lambda: login(UserP, PassP)).grid(row=3, column=0, sticky=tk.W, pady=4)



root.mainloop()
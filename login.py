from dashboard import IMS
from tkinter import *
from PIL import ImageTk, Image
import sqlite3
from tkinter import messagebox
import os

class LoginSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Inventory Management System | Login")
        self.root.geometry("1350x700+0+0")
        self.root.config(bg="#fafafa")

        # === Image Slideshow Logic ===
        self.image_paths = [os.path.join("images", f"logo{i}.png") for i in range(1, 6)]
        self.current_image_index = 0
        self.photo_images = [] # To prevent garbage collection issues
        self.after_id = None # To store the after() job ID

        # Preload all images
        for path in self.image_paths:
            try:
                pil_img = Image.open(path)
                pil_img = pil_img.resize((400, 400), Image.LANCZOS)
                self.photo_images.append(ImageTk.PhotoImage(pil_img))
            except FileNotFoundError:
                messagebox.showerror("Image Error", f"Could not find image: {path}. Please ensure all 5 images (logo1.png to logo5.png) are in the 'images' folder.")
                self.root.destroy()
                return

        # Create the label that will display the images
        self.lbl_phone_image = Label(self.root, bd=0)
        self.lbl_phone_image.place(x=200, y=120)

        # Start the slideshow
        self.animate_images()
        
        # === Login Frame ===
        login_frame = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        login_frame.place(x=650, y=150, width=350, height=400)

        title = Label(login_frame, text="Login System", font=("Elephant", 30, "bold"), bg="white").place(x=0, y=30, relwidth=1)

        lbl_user = Label(login_frame, text="Employee ID", font=("Andalus", 15), bg="white", fg="#767171").place(x=50, y=100)
        self.employee_id = Entry(login_frame, font=("times new roman", 15), bg="#ECECEC")
        self.employee_id.place(x=50, y=140, width=250)

        lbl_pass = Label(login_frame, text="Password", font=("Andalus", 15), bg="white", fg="#767171").place(x=50, y=180)
        self.password = Entry(login_frame, show="*", font=("times new roman", 15), bg="#ECECEC")
        self.password.place(x=50, y=220, width=250)

        btn_login = Button(login_frame, text="Login", command=self.login, font=("Arial Rounded MT Bold", 15), bg="#00B0F0", activebackground="#00B0F0", fg="white", activeforeground="white", cursor="hand2").place(x=50, y=280, width=250, height=35)
        
        hr = Label(login_frame, bg="lightgray").place(x=50, y=340, width=250, height=2)
        
        btn_forgot = Button(login_frame, text="Forgot Password?", font=("times new roman", 13), bg="white", fg="#00759E", bd=0, activebackground="white", activeforeground="#00759E").place(x=100, y=350)

    def animate_images(self):
        self.lbl_phone_image.config(image=self.photo_images[self.current_image_index])
        self.current_image_index = (self.current_image_index + 1) % len(self.photo_images)
        # Store the ID returned by after() so we can cancel it later
        self.after_id = self.root.after(3000, self.animate_images)

    def login(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        
        try:
            if self.employee_id.get() == "" or self.password.get() == "":
                messagebox.showerror("Error", "All fields are required", parent=self.root)
            else:
                cur.execute("SELECT utype FROM employee WHERE eid=? AND pass=?", (self.employee_id.get(), self.password.get()))
                user = cur.fetchone()

                if user is None:
                    messagebox.showerror("Error", "Invalid Employee ID or Password", parent=self.root)
                else:
                    # Cancel the pending animate_images call before destroying the window
                    if self.after_id:
                        self.root.after_cancel(self.after_id)
                    
                    self.root.destroy()
                    
                    dashboard_window = Tk()
                    IMS(dashboard_window)
                    dashboard_window.mainloop()
                    
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
            con.close()

if __name__ == "__main__":
    root = Tk()
    obj = LoginSystem(root)
    root.mainloop()
from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import sqlite3

class CategoryClass:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+220+130")
        self.root.title("Inventory Management System | Category Details")
        self.root.config(bg="white")
        self.root.focus_force()

        # All Variables
        self.var_cat_id = StringVar()
        self.var_name = StringVar()
        self.var_desc = StringVar() # NEW: For Description

        # Title
        lbl_title = Label(self.root, text="Manage Product Category", font=("goudy old style", 30), bg="#184a45", fg="white", bd=3, relief=RIDGE)
        lbl_title.pack(side=TOP, fill=X, padx=10, pady=20)

        # === Input Frame ===
        input_frame = Frame(self.root, bg="white")
        input_frame.place(x=50, y=100, width=550, height=380) # Adjusted size for inputs

        # Category ID (Display only)
        lbl_cat_id = Label(input_frame, text="Category ID", font=("goudy old style", 15), bg="white").place(x=0, y=50)
        txt_cat_id = Entry(input_frame, textvariable=self.var_cat_id, font=("goudy old style", 15), bg="lightyellow", state='readonly') # Readonly as it's auto-generated/selected
        txt_cat_id.place(x=150, y=50, width=200)

        # Category Name
        lbl_name = Label(input_frame, text="Category Name", font=("goudy old style", 15), bg="white").place(x=0, y=100)
        txt_name = Entry(input_frame, textvariable=self.var_name, font=("goudy old style", 15), bg="lightyellow")
        txt_name.place(x=150, y=100, width=200)

        # Description
        lbl_desc = Label(input_frame, text="Description", font=("goudy old style", 15), bg="white").place(x=0, y=150)
        self.txt_desc_area = Text(input_frame, font=("goudy old style", 15), bg="lightyellow") # Using Text widget for multi-line
        self.txt_desc_area.place(x=150, y=150, width=350, height=100)

        # Buttons
        btn_add = Button(input_frame, text="Add", command=self.add, font=("goudy old style", 15, "bold"), bg="#4caf50", fg="white", cursor="hand2")
        btn_add.place(x=150, y=280, width=100, height=40)
        btn_update = Button(input_frame, text="Update", command=self.update, font=("goudy old style", 15, "bold"), bg="#2196f3", fg="white", cursor="hand2") # Added Update button
        btn_update.place(x=260, y=280, width=100, height=40)
        btn_delete = Button(input_frame, text="Delete", command=self.delete, font=("goudy old style", 15, "bold"), bg="red", fg="white", cursor="hand2")
        btn_delete.place(x=370, y=280, width=100, height=40)
        btn_clear = Button(input_frame, text="Clear", command=self.clear, font=("goudy old style", 15, "bold"), bg="#607d8b", fg="white", cursor="hand2") # Added Clear button
        btn_clear.place(x=480, y=280, width=100, height=40)


        # Category Details Table
        cat_frame = Frame(self.root, bd=3, relief=RIDGE)
        cat_frame.place(x=620, y=100, width=450, height=380) # Adjusted position and size

        scrolly = Scrollbar(cat_frame, orient=VERTICAL)
        scrollx = Scrollbar(cat_frame, orient=HORIZONTAL)

        self.CategoryTable = ttk.Treeview(cat_frame, columns=("cid", "name", "desc"), yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.CategoryTable.xview)
        scrolly.config(command=self.CategoryTable.yview)

        self.CategoryTable.heading("cid", text="Category ID")
        self.CategoryTable.heading("name", text="Category Name")
        self.CategoryTable.heading("desc", text="Description")
        self.CategoryTable["show"] = "headings"
        self.CategoryTable.column("cid", width=80)
        self.CategoryTable.column("name", width=150)
        self.CategoryTable.column("desc", width=150)
        self.CategoryTable.pack(fill=BOTH, expand=1)
        self.CategoryTable.bind("<ButtonRelease-1>", self.get_data)

        # Image (Removed the large image for better layout, or you can place a smaller one)
        # If you still want an image, you'd need to adjust the layout significantly.
        # For now, let's prioritize the fields you showed.
        
        self.show()

    # Database Functions
    def add(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            if self.var_name.get() == "":
                messagebox.showerror("Error", "Category name must be required", parent=self.root)
            else:
                cur.execute("SELECT * FROM category WHERE name=?", (self.var_name.get(),))
                row = cur.fetchone()
                if row is not None:
                    messagebox.showerror("Error", "This category already exists, try different", parent=self.root)
                else:
                    cur.execute("INSERT INTO category (name, desc) VALUES (?,?)", (
                        self.var_name.get(),
                        self.txt_desc_area.get('1.0', END).strip() # Get text from Text widget, strip whitespace
                    ))
                    con.commit()
                    messagebox.showinfo("Success", "Category Added Successfully", parent=self.root)
                    self.show()
                    self.clear() # Clear fields after adding
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
            con.close()

    def show(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            cur.execute("SELECT * FROM category")
            rows = cur.fetchall()
            self.CategoryTable.delete(*self.CategoryTable.get_children())
            for row in rows:
                self.CategoryTable.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
            con.close()

    def get_data(self, ev):
        f = self.CategoryTable.focus()
        content = (self.CategoryTable.item(f))
        row = content['values']
        self.var_cat_id.set(row[0])
        self.var_name.set(row[1])
        self.txt_desc_area.delete('1.0', END)
        self.txt_desc_area.insert(END, row[2]) # Populate description

    def update(self): # NEW: Update function
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            if self.var_cat_id.get() == "":
                messagebox.showerror("Error", "Please select a category from the list to update", parent=self.root)
            elif self.var_name.get() == "":
                messagebox.showerror("Error", "Category Name is required", parent=self.root)
            else:
                cur.execute("SELECT * FROM category WHERE name=? AND cid!=?", (self.var_name.get(), self.var_cat_id.get()))
                row = cur.fetchone()
                if row is not None:
                    messagebox.showerror("Error", "This category name already exists, try different", parent=self.root)
                else:
                    cur.execute("UPDATE category SET name=?, desc=? WHERE cid=?", (
                        self.var_name.get(),
                        self.txt_desc_area.get('1.0', END).strip(),
                        self.var_cat_id.get()
                    ))
                    con.commit()
                    messagebox.showinfo("Success", "Category Updated Successfully", parent=self.root)
                    self.show()
                    self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
            con.close()

    def delete(self):
        con = sqlite3.connect(database=r'ims.db')
        cur = con.cursor()
        try:
            if self.var_cat_id.get() == "":
                messagebox.showerror("Error", "Please select a category from the list to delete", parent=self.root)
            else:
                op = messagebox.askyesno("Confirm", "Do you really want to delete?", parent=self.root)
                if op == True:
                    cur.execute("DELETE FROM category WHERE cid=?", (self.var_cat_id.get(),))
                    con.commit()
                    messagebox.showinfo("Delete", "Category Deleted Successfully", parent=self.root)
                    self.show()
                    self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)
        finally:
            con.close()

    def clear(self): # NEW: Clear function
        self.var_cat_id.set("")
        self.var_name.set("")
        self.txt_desc_area.delete('1.0', END)
        self.show() # Refresh table

if __name__ == "__main__":
    root = Tk()
    obj = CategoryClass(root)
    root.mainloop()
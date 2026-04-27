import tkinter as tk
from tkinter import ttk,messagebox

class RestaurantOderManagement:
    def __inti__(self,root):
        self.root=root
        self.root.title("Restaurant Management App")

        self.menu_item={
            "Fries Meal":2,
            "Lunch Meal":2,
            "Fries Meal":3,
            "Burger Meal":4,
            "Pizza Meal":2.5,
            "Drinks Meal":1,
        }

        self.exchange_rate=82
        self.setup_background(root)
        frame=ttk.Frame(root)
        frame.place(relx=0.5,rely=0.5,anchor=tk.CENTER)

        ttk.Label(
            frame,
            text="Restaurant Order Management",
            font=("Arial",20,"bold")
        ).grid(row=0,columnspan=3,padx=10,pady=10)

        self.menu_labels={}
        self.menu_quantities={}

        for i, (item,price) in enumerate(self.menu_item.item(),start=1):
            label=ttk.Label(
                frame,
                text=f"{item} (${price})",
                font=("Arial",20)
            )

            label.grid(row=i,column=0,padx=10,pady=5)
            self.menu_labels[item]=label

            quantity_entry=ttk.Entry(frame,width=5)
            quantity_entry.grid(row=i,column=0,padx=10,pady=5)
            self.menu_quantities[item]=quantity_entry

        self.currency_var=tk.StringVar()
        ttk.Label(
            frame,
            text="Currency:",
            font=("Arial",12) 
        ).grid(
            row=len()
        )

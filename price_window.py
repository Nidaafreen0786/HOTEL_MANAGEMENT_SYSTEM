from tkinter import *

def price():
    roo = Tk()
    roo.title("Price List - Nida Restaurant")
    roo.geometry("600x350")
    roo.configure(bg="#f5f5f5")

    # ---------------- HEADING ---------------- #
    Label(roo, text="Nida Restaurant Price List",
          font=("Arial", 18, "bold"),
          bg="#f5f5f5", fg="#fc5a03").pack(pady=10)

    # ---------------- FRAME ---------------- #
    frame = Frame(roo, bg="#ffffff", bd=5, relief=RIDGE)
    frame.pack(pady=10)

    # ---------------- HEADERS ---------------- #
    Label(frame, text="ITEM", font=("Arial", 14, "bold"),
          width=20, bg="#ffffff").grid(row=0, column=0, padx=10, pady=5)

    Label(frame, text="PRICE (₹)", font=("Arial", 14, "bold"),
          width=10, bg="#ffffff").grid(row=0, column=1, padx=10, pady=5)

    # ---------------- ITEMS ---------------- #
    items = [
        ("Drink", 60),
        ("Burger King", 79),
        ("Cherry", 35),
        ("Nacho Fries", 79),
        ("Pizza", 199),
        ("Biscuits", 15),
        ("Roll", 60),
        ("Tea", 10)
    ]

    # ---------------- DISPLAY ITEMS ---------------- #
    for i, (name, price) in enumerate(items, start=1):
        Label(frame, text=name,
              font=("Arial", 12),
              bg="#ffffff").grid(row=i, column=0, padx=10, pady=3)

        Label(frame, text=f"₹ {price}",
              font=("Arial", 12),
              fg="#ED420B",
              bg="#ffffff").grid(row=i, column=1, padx=10, pady=3)

    # ---------------- CLOSE BUTTON ---------------- #
    Button(roo, text="Close", font=("Arial", 12, "bold"),
           bg="#fc5a03", fg="white",
           command=roo.destroy).pack(pady=10)

    roo.mainloop()
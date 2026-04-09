import random
from pdf_generator import generate_pdf

def total(dringE, burger_kingE, cherry, nacho_fries, pizza, biscuits, roll, tea,
          p1_label, p2_label, p3_label, p4_label, p5_label, order_label):

    try:
        # ---------------- GET INPUT VALUES ---------------- #
        price1 = int(dringE.get() or 0)
        price2 = int(burger_kingE.get() or 0)
        price3 = int(cherry.get() or 0)
        price4 = int(nacho_fries.get() or 0)
        price5 = int(pizza.get() or 0)
        price6 = int(biscuits.get() or 0)
        price7 = int(roll.get() or 0)
        price8 = int(tea.get() or 0)

        # ---------------- ITEM CALCULATIONS ---------------- #
        p1 = price1 * 60
        p2 = price2 * 79
        p3 = price3 * 35
        p4 = price4 * 79
        p5 = price5 * 199
        p6 = price6 * 15
        p7 = price7 * 60
        p8 = price8 * 10

        # ---------------- TOTAL COST ---------------- #
        cost = p1 + p2 + p3 + p4 + p5 + p6 + p7 + p8

        # ---------------- SERVICE & TAX ---------------- #
        service = round(cost / 30, 2)
        tax = round(cost / 3, 2)

        # ---------------- FINAL TOTAL ---------------- #
        total_amt = round(cost + service + tax, 2)

        # ---------------- DISPLAY VALUES ---------------- #
        p1_label.config(text=f"₹ {cost}")
        p2_label.config(text=f"₹ {service}")
        p3_label.config(text=f"₹ {tax}")
        p4_label.config(text=f"₹ {cost}")
        p5_label.config(text=f"₹ {total_amt}")

        # ---------------- ORDER NUMBER ---------------- #
        order_no = random.randint(1000, 9999)
        order_label.config(text=str(order_no))

        # ---------------- PREPARE ITEMS LIST ---------------- #
        items = [
            ("Drink", price1, p1),
            ("Burger King", price2, p2),
            ("Cherry", price3, p3),
            ("Nacho Fries", price4, p4),
            ("Pizza", price5, p5),
            ("Biscuits", price6, p6),
            ("Roll", price7, p7),
            ("Tea", price8, p8)
        ]

        # ---------------- GENERATE PDF ---------------- #
        generate_pdf(order_no, items, cost, service, tax, total_amt)

    except ValueError:
        # If user enters invalid input
        from tkinter import messagebox
        messagebox.showerror("Input Error", "Please enter valid numbers only")
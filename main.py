from tkinter import *

# Import modules
from price_window import price
from billing import total
from utils import clear, reset, quit_fun, clock
from calculator import setup_calculator

# ---------------- MAIN WINDOW ---------------- #
root = Tk()
root.geometry("1000x700")
root.title("Hotel Management System")

# ---------------- HEADING ---------------- #
heading1 = Label(root, text="Hotel Management", font="arial 30 bold", fg="#fc5a03")
heading2 = Label(root, text="Nida Restaurant", font="arial 18 bold", fg="#fc5a03")

heading1.place(x=350, y=10)
heading2.place(x=400, y=80)

# ---------------- FRAMES ---------------- #
frame1 = Frame(root, height=420, width=330, bd=10, bg="#ED420B", relief=SUNKEN)
frame1.place(x=40, y=140)

frame2 = Frame(root, height=420, width=330, bd=10, bg="#33A9CE", relief=SUNKEN)
frame2.place(x=380, y=140)

frame3 = Frame(root, height=100, width=670, bd=10, bg="#ED420B", relief=SUNKEN)
frame3.place(x=40, y=565)

cal_frame = Frame(root, height=500, width=450, bd=10, relief=SUNKEN)
cal_frame.place(x=750, y=150)

frame_time = Frame(root, height=100, width=200, bd=10, relief=SUNKEN)
frame_time.place(x=100, y=50)

# ---------------- TIME ---------------- #
label_time = Label(frame_time, font=("arial", 20), bg="black", fg="#ED420B")
label_time.pack()
clock(label_time, root)

# ---------------- ENTRY FIELDS ---------------- #
dringE = Entry(frame1)
burger_kingE = Entry(frame1)
cherry = Entry(frame1)
nacho_fries = Entry(frame1)
pizza = Entry(frame1)
biscuits = Entry(frame1)
roll = Entry(frame1)
tea = Entry(frame1)

# Place Entries
dringE.place(x=130, y=35)
burger_kingE.place(x=130, y=80)
cherry.place(x=130, y=125)
nacho_fries.place(x=130, y=170)
pizza.place(x=130, y=215)
biscuits.place(x=130, y=260)
roll.place(x=130, y=305)
tea.place(x=130, y=350)

# ---------------- LABELS (ITEMS) ---------------- #
Label(frame1, text="Drink", bg="#ED420B").place(x=10, y=35)
Label(frame1, text="Burger King", bg="#ED420B").place(x=10, y=80)
Label(frame1, text="Cherry", bg="#ED420B").place(x=10, y=125)
Label(frame1, text="Nacho Fries", bg="#ED420B").place(x=10, y=170)
Label(frame1, text="Pizza", bg="#ED420B").place(x=10, y=215)
Label(frame1, text="Biscuits", bg="#ED420B").place(x=10, y=260)
Label(frame1, text="Roll", bg="#ED420B").place(x=10, y=305)
Label(frame1, text="Tea", bg="#ED420B").place(x=10, y=350)

# ---------------- BILL DISPLAY LABELS ---------------- #
order_label = Label(frame2, font="arial 12 bold", bg="#33A9CE")
p1_label = Label(frame2, font="arial 12 bold", bg="#33A9CE")
p2_label = Label(frame2, font="arial 12 bold", bg="#33A9CE")
p3_label = Label(frame2, font="arial 12 bold", bg="#33A9CE")
p4_label = Label(frame2, font="arial 12 bold", bg="#33A9CE")
p5_label = Label(frame2, font="arial 12 bold", bg="#33A9CE")

# Static Labels
Label(frame2, text="Order No", bg="#33A9CE").place(x=10, y=40)
Label(frame2, text="Cost", bg="#33A9CE").place(x=10, y=80)
Label(frame2, text="Service", bg="#33A9CE").place(x=10, y=120)
Label(frame2, text="Tax", bg="#33A9CE").place(x=10, y=160)
Label(frame2, text="Sub Total", bg="#33A9CE").place(x=10, y=200)
Label(frame2, text="Total", bg="#33A9CE").place(x=10, y=240)

# Place dynamic labels
order_label.place(x=200, y=40)
p1_label.place(x=200, y=80)
p2_label.place(x=200, y=120)
p3_label.place(x=200, y=160)
p4_label.place(x=200, y=200)
p5_label.place(x=200, y=240)

# ---------------- TEXT AREA ---------------- #
text = Text(root, height=8, width=25)
text.place(x=750, y=500)

# ---------------- BUTTONS ---------------- #
Button(frame3, text="Price", font="arial 15 bold", command=price).place(x=50, y=10)

Button(frame3, text="Total", font="arial 15 bold",
       command=lambda: total(dringE, burger_kingE, cherry, nacho_fries,
                             pizza, biscuits, roll, tea,
                             p1_label, p2_label, p3_label,
                             p4_label, p5_label, order_label)).place(x=150, y=10)

Button(frame3, text="Reset", font="arial 15 bold",
       command=lambda: reset(dringE, burger_kingE, cherry, nacho_fries,
                             pizza, biscuits, roll, tea,
                             p1_label, p2_label, p3_label,
                             p4_label, p5_label, order_label)).place(x=250, y=10)

Button(frame3, text="Quit", font="arial 15 bold",
       command=lambda: quit_fun(root)).place(x=350, y=10)

Button(root, text="Clear", command=lambda: clear(text)).place(x=760, y=460)

# ---------------- CALCULATOR ---------------- #
setup_calculator(cal_frame)

# ---------------- RUN ---------------- #
root.mainloop()
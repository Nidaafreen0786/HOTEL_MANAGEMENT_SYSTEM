from tkinter import *
import time

# ---------------- CLEAR TEXT AREA ---------------- #
def clear(text):
    text.delete(1.0, END)


# ---------------- RESET ALL FIELDS ---------------- #
def reset(dringE, burger_kingE, cherry, nacho_fries, pizza, biscuits, roll, tea,
          p1_label, p2_label, p3_label, p4_label, p5_label, order_label):

    # Clear Entry Fields
    dringE.delete(0, END)
    burger_kingE.delete(0, END)
    cherry.delete(0, END)
    nacho_fries.delete(0, END)
    pizza.delete(0, END)
    biscuits.delete(0, END)
    roll.delete(0, END)
    tea.delete(0, END)

    # Clear Labels
    p1_label.config(text="")
    p2_label.config(text="")
    p3_label.config(text="")
    p4_label.config(text="")
    p5_label.config(text="")
    order_label.config(text="")


# ---------------- QUIT APPLICATION ---------------- #
def quit_fun(root):
    root.destroy()


# ---------------- CLOCK FUNCTION ---------------- #
def clock(label, root):
    current_time = time.strftime("%H:%M:%S")
    label.config(text=current_time)
    root.after(1000, lambda: clock(label, root))
from tkinter import *
from tkinter import messagebox

def setup_calculator(cal_frame):

    val = ""
    A = 0
    operator = ""

    data = StringVar()

    # ---------------- Functions ---------------- #

    def btn_click(num):
        nonlocal val
        val = val + str(num)
        data.set(val)

    def btn_operator(op):
        nonlocal A, operator, val
        try:
            A = int(val)
            operator = op
            val = val + op
            data.set(val)
        except:
            messagebox.showerror("Error", "Invalid Input")

    def btn_clear():
        nonlocal A, operator, val
        A = 0
        operator = ""
        val = ""
        data.set(val)

    def result():
        nonlocal A, operator, val
        try:
            val2 = val
            if operator == "+":
                B = int(val2.split("+")[1])
                C = A + B
            elif operator == "-":
                B = int(val2.split("-")[1])
                C = A - B
            elif operator == "*":
                B = int(val2.split("*")[1])
                C = A * B
            elif operator == "/":
                B = int(val2.split("/")[1])
                if B == 0:
                    messagebox.showerror("Error", "Division by 0 not allowed")
                    return
                C = int(A / B)
            else:
                return

            data.set(C)
            val = str(C)

        except:
            messagebox.showerror("Error", "Invalid Calculation")

    # ---------------- Display ---------------- #

    lbl = Label(cal_frame,
                text="",
                anchor=SE,
                font=("Verdana", 20),
                textvariable=data,
                bg="white",
                fg="black")
    lbl.pack(expand=True, fill="both")

    # ---------------- Button Rows ---------------- #

    btnrow1 = Frame(cal_frame)
    btnrow1.pack(expand=True, fill="both")

    btnrow2 = Frame(cal_frame)
    btnrow2.pack(expand=True, fill="both")

    btnrow3 = Frame(cal_frame)
    btnrow3.pack(expand=True, fill="both")

    btnrow4 = Frame(cal_frame)
    btnrow4.pack(expand=True, fill="both")

    # ---------------- Buttons ---------------- #

    # Row 1
    Button(btnrow1, text="1", font=("Verdana", 22), command=lambda: btn_click(1)).pack(side=LEFT, expand=True, fill="both")
    Button(btnrow1, text="2", font=("Verdana", 22), command=lambda: btn_click(2)).pack(side=LEFT, expand=True, fill="both")
    Button(btnrow1, text="3", font=("Verdana", 22), command=lambda: btn_click(3)).pack(side=LEFT, expand=True, fill="both")
    Button(btnrow1, text="+", font=("Verdana", 22), command=lambda: btn_operator("+")).pack(side=LEFT, expand=True, fill="both")

    # Row 2
    Button(btnrow2, text="4", font=("Verdana", 22), command=lambda: btn_click(4)).pack(side=LEFT, expand=True, fill="both")
    Button(btnrow2, text="5", font=("Verdana", 22), command=lambda: btn_click(5)).pack(side=LEFT, expand=True, fill="both")
    Button(btnrow2, text="6", font=("Verdana", 22), command=lambda: btn_click(6)).pack(side=LEFT, expand=True, fill="both")
    Button(btnrow2, text="-", font=("Verdana", 22), command=lambda: btn_operator("-")).pack(side=LEFT, expand=True, fill="both")

    # Row 3
    Button(btnrow3, text="7", font=("Verdana", 22), command=lambda: btn_click(7)).pack(side=LEFT, expand=True, fill="both")
    Button(btnrow3, text="8", font=("Verdana", 22), command=lambda: btn_click(8)).pack(side=LEFT, expand=True, fill="both")
    Button(btnrow3, text="9", font=("Verdana", 22), command=lambda: btn_click(9)).pack(side=LEFT, expand=True, fill="both")
    Button(btnrow3, text="*", font=("Verdana", 22), command=lambda: btn_operator("*")).pack(side=LEFT, expand=True, fill="both")

    # Row 4
    Button(btnrow4, text="C", font=("Verdana", 22), command=btn_clear).pack(side=LEFT, expand=True, fill="both")
    Button(btnrow4, text="0", font=("Verdana", 22), command=lambda: btn_click(0)).pack(side=LEFT, expand=True, fill="both")
    Button(btnrow4, text="=", font=("Verdana", 22), command=result).pack(side=LEFT, expand=True, fill="both")
    Button(btnrow4, text="/", font=("Verdana", 22), command=lambda: btn_operator("/")).pack(side=LEFT, expand=True, fill="both")
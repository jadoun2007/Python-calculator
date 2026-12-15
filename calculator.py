
import tkinter as tk

# Main Window
root = tk.Tk()
root.title("Python Calculator")
root.geometry("350x450")
root.resizable(False, False)
root.configure(bg="#202020")

# Display
entry = tk.Entry(
    root,
    font=("Arial", 25),
    borderwidth=5,
    relief="ridge",
    justify="right"
)
entry.pack(fill="x", padx=15, pady=20, ipady=15)


# Button Functions
def click(value):
    entry.insert(tk.END, value)


def clear():
    entry.delete(0, tk.END)


def calculate():
    try:
        expression = entry.get()
        result = eval(expression)

        entry.delete(0, tk.END)
        entry.insert(0, str(result))

    except ZeroDivisionError:
        clear()
        entry.insert(0, "Cannot divide by 0")

    except Exception:
        clear()
        entry.insert(0, "Invalid Input")


# Calculator Buttons
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "C", "+"]
]

for row in buttons:
    frame = tk.Frame(root, bg="#202020")
    frame.pack(expand=True, fill="both")

    for item in row:
        if item == "C":
            command = clear
        else:
            command = lambda x=item: click(x)

        tk.Button(
            frame,
            text=item,
            font=("Arial", 18, "bold"),
            bg="#404040",
            fg="white",
            command=command
        ).pack(
            side="left",
            expand=True,
            fill="both",
            padx=3,
            pady=3
        )


# Equal Button
tk.Button(
    root,
    text="=",
    font=("Arial", 20, "bold"),
    bg="#FF9500",
    fg="white",
    command=calculate
).pack(fill="both", padx=5, pady=8, ipady=8)


# Run Application
root.mainloop()

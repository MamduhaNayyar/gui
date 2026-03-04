import tkinter as tk
from http.cookiejar import cut_port_re

window=tk.Tk()
window.title("WELCOME")
window.geometry("500x500")

label=tk.Label(window, text="Hello, Tkinter", font=("Times New Roman", 50), bg="purple", fg="pink", padx=10, pady=10 )
label.pack()

button = tk.Button(window, text="Click Me", width=15, bg="pink", fg="purple", command=lambda:print("Button clicked"))
button.pack()

def changetext():
    button.config(text="Text changed")

button=tk.Button(text="hello", width=20,bg="purple", fg="pink", command=changetext )
button.pack()

label=tk.Label(window, text="Hello, again", font=("Times New Roman", 12), bg="pink", fg="purple", padx=10, pady=10)
label.pack()

current_text=label.cget("text")
print(current_text)
current_colour=label.cget("fg")
print(current_colour)

print(label.cget("padx"))
print(label.cget("pady"))

def button_click():
    current_colour=button.cget("bg")
    if current_colour=="purple":
        button.config(bg="pink")
    elif current_colour=="pink":
        button.config(bg="purple")

button=tk.Button(text="colour change", bg="purple", width=10, fg="white", command=button_click)
button.pack()

window.mainloop()

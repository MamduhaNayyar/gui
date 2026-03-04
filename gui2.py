import tkinter as tk
window = tk.Tk()
def button_click():
    print("Button clicked, lessgoooooooo")
    label.config(bg="blue")
    button.config(bg="yellow")
    print("hello bro ramadan kareem bro", entry.get())

window.title=("MY WINDOW")
window.geometry("500x500")
label=tk.Label(window, text="Welcome to my first window", font=("Times New Roman", 16, "bold"), bg=("pink"),fg=("purple"))
label.pack()
button=tk.Button(window,text="Click me", bg="purple", fg="pink", font=("Times New Roman", 12, "bold"),command=button_click)
button.pack()
entry=tk.Entry(window,width=50,font=("Times New Roman", 12))
entry.pack()
window.mainloop()
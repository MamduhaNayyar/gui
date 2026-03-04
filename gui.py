import tkinter as tk
window = tk.Tk()
window.title("MY FIRST GUI APP")
window.geometry("500x500")


label=tk.Label(window, text="HELLO, TKINTER", font=("Arial", 25, "bold"), bg=("purple"),fg=("pink"))
label.pack()
label.pack()
label=tk.Label(window, text="Welcome to my first window", font=("Times New Roman", 16, "bold"), bg=("pink"),fg=("purple"))
label.pack()
label.pack()
label=tk.Label(window, text="First GUI", font=("Calibri", 14, "bold"), bg=("purple"),fg=("pink"))
label.pack()
label.pack()
label=tk.Label(window,text="this is a window", font=("Times New Roman", 12, "bold"), bg=("pink"),fg=("purple"))
label.pack()
window.mainloop()

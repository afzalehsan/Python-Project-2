import webbrowser as wb
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

window = Tk()
window.title("Google Search")
window.geometry("550x300")
# window.resizable(False, False)

def search():
    entred_value = find_info.get()
    if entred_value.strip() == "":
        messagebox.showwarning("Warning!", "Please provide keywords to perform Search!")
    else:
        wb.open_new("https://www.google.com/search?q=" + entred_value)

# Trying to put google logo
logo = PhotoImage(file=r"C:\\Users\\ehsan\\OneDrive\\Documents\\SkillUp\\PythonScripts\\googlesearch\\ealogo.png")
Label(window, image=logo, height=150, width=450).place(x=50, y=20)

Label(window, text="Personal Search Engine", font="ariel 12").pack(padx=10, pady=120)

# Trying to fetch keywords entered by the user
find_info = StringVar()
find = Entry(window, font="10", bd=2, textvariable=find_info, width=25)
find.place(x=140, y=210)

# Create search button
Button(window, text="Search", font="ariel 10 bold", bd=2, command=search).place(x=380, y=205)

# Creator Signature
Label(window, text="Copyright © EA 2022", font="ariel 8").place(x=10, y=250)
Label(window, text="All Rights Reserved : Ehsan Afzal", font="ariel 8").place(x=10, y=270)

window.mainloop()

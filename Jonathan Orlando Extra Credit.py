# Jonathan Orlando Extra Credit

#Converted Age Calculator using place():

from tkinter import *
import datetime

root = Tk()
root.geometry("400x180")
root.title("Age Calculator")

def calculateage():
    birthdate = datetime.datetime(int(YearVariable.get()), int(MonthVariable.get()), int(DayVariable.get()))
    age = datetime.datetime.now() - birthdate
    convertdays = int(age.days)
    ageyears = round(convertdays/365, 2)
    Label(text=f"{NameVariable.get()} your age is {ageyears}").place(x=150, y=140)

# Labels using place()
lb1 = Label(root, text="Your Name").place(x=50, y=20)
lb2 = Label(root, text="Year").place(x=50, y=50)
lb3 = Label(root, text="Month").place(x=50, y=80)
lb4 = Label(root, text="Day").place(x=50, y=110)

NameVariable = StringVar()
YearVariable = StringVar()
MonthVariable = StringVar()
DayVariable = StringVar()

# Entry widgets using place()
EntryName = Entry(root, textvariable=NameVariable).place(x=150, y=20)
EntryYear = Entry(root, textvariable=YearVariable).place(x=150, y=50)
EntryMonth = Entry(root, textvariable=MonthVariable).place(x=150, y=80)
EntryDay = Entry(root, textvariable=DayVariable).place(x=150, y=110)

# Submit button using place()
button1 = Button(root, text="Submit", command=calculateage)
button1.place(x=150, y=140)

root.mainloop()

#Converted YouTube Video Downloader using place():

import tkinter as tk
from pytube import YouTube

def Download_Video():
    url = YouTube(str(yourlink.get()))
    video = url.streams.get_highest_resolution()
    video.download()
    tk.Label(root, text='Your Video is downloaded!', font='arial 15',
             fg="White", bg="#EC7063").place(x=10, y=140)

root = tk.Tk()
root.geometry("600x200")
root.config(bg="#EC7063")
root.resizable(0, 0)
root.title('YouTube Video Downloader')

yourlink = tk.StringVar()

# Labels using place() instead of pack()
tk.Label(root, text=' Youtube Video Downloader ', font='arial 20 bold',
         fg="White", bg="Black").place(x=150, y=10)

tk.Label(root, text=' Put your youtube link below ', font='arial 20 bold',
         fg="White", bg="purple").place(x=150, y=60)

# Link entry using place()
link_entry = tk.Entry(root, width=70, textvariable=yourlink)
link_entry.place(x=50, y=100)

# Download button using place()
download_btn = tk.Button(root, text='DOWNLOAD VIDEO', font='arial 15 bold',
                        bg='red', padx=2, command=Download_Video)
download_btn.place(x=220, y=140)

root.mainloop()
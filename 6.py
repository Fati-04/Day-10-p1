from tkinter import *
root = Tk()
v = IntVar()
root.geometry('50x50')
Radiobutton(root, text='GfG', variable=v, value=3).grid(row=0, column=0)
Radiobutton(root, text='MIT', variable=v, value=2).grid(row=0, column=1)
mainloop()
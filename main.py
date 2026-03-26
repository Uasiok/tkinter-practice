from tkinter import *

clicks = 0

color = 0

def screen_update():
    global color
    global label
    label_color = "#" + "0"*(6-len(str(color))) + str(color) 
    label.config(bg = label_color)
    color += 20
    root.after(10,screen_update)
    return

def onpress(event):
    global clicks
    global label
    clicks = clicks + 1
    label.config(text = f"{clicks} кликов")
    label.place(x = 150, y = clicks)
    return
def onclick():
    global clicks
    global label
    clicks = clicks + 1
    label.config(text = f"{clicks} кликов")
    label.place(x = 150, y = clicks)
    global helper
    
    return

root = Tk()
root.geometry("640x480")

label = Label(text = "Hello, world!")
label.place(anchor = "center", x = 320, y = 100, width = 200, height = 200)
label.config(bg = "#000000")

button = Button()
button.config(text = "Click me!", command = onclick)
button.place(x = 150, y = 200)

root.bind("<Up>", onpress)
screen_update()
root.mainloop()

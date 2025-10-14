from tkinter import *

window = Tk()
window.title("event handler")
window.geometry("100x100")

def hkeypress(event):
    """print the character associated to the key pressed"""
    print(event.char)

window.bind("<Key>", hkeypress)

def hclick(event):
    print("\nthe button was clicked?!")

button = Button(text="click me")
button.pack()

button.bind("<Button-1>", hclick)

window.mainloop()
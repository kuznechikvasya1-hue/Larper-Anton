import tkinter as tk
import random as rm
import time

moles = []
score = [0]

root = tk.Tk()
root.geometry("800x800")
root.config(background="black")

score_label = tk.Label(text=f"убито кротов: {score[0]}")


def create_moles():
    for moler in moles:
        moler.destroy()
    moles.clear()
    amount = rm.randint(1, 4)
    for x in range(amount):
        mole = tk.Button(root, text="🐀🐀🐀", command=lambda ident = x: moles[ident].destroy() ; score[0] = score[0] + 1, background="#640000", foreground="red")
        moles.append(mole)
        mole.place(x=rm.randint(25, 775), y=rm.randint(25, 775))

def first_minigame():
    create_moles()
    score_label.config(text=f"убито кротов: {score[0]}")
    root.after(2000, first_minigame)

first_minigame()

root.mainloop()

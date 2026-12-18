import tkinter as tk
import random as rm

moles = []
score = [0]
seconds = [80]
timer_finished = [False]

root = tk.Tk()
root.geometry("800x800")
root.config(background="black")

time_label = tk.Label(root, text=f"Осталось времени: {seconds[0]//60}:{seconds[0]%60}" , foreground="red", background="#640000", font=("Times New Roman", 20))
time_label.pack()
score_label = tk.Label(root, text=f"убито кротов: {score[0]}", foreground="red", background="#640000", font=("Times New Roman", 20))
score_label.pack()

def destroy_mole(id_of_mole):
    moles[id_of_mole].destroy()
    score[0] += 1
    score_label.config(text=f"убито кротов: {score[0]}")

def create_moles():
    for moler in moles:
        moler.destroy()
    moles.clear()
    amount = rm.randint(1, 4)
    for x in range(amount):
        mole = tk.Button(root, text="🐀🐀🐀", command=lambda ident = x: destroy_mole(ident), background="#640000", foreground="red", activebackground="red", activeforeground="#640000")
        moles.append(mole)
        mole.place(x=rm.randint(25, 775), y=rm.randint(25, 775))

def first_minigame():
    if timer_finished[0] == False:
        create_moles()
        root.after(2000, first_minigame)
    else:
        for mole in moles:
            mole.destroy()
        score_label.destroy()
        time_label.destroy()
        final_label = tk.Label(root, text=f"вы убили {score[0]} кротов." , foreground="red", background="#640000", font=("Times New Roman", 20))
        final_label.pack()
        leave_button = tk.Button(root, text="Закончить игру.", command=lambda: root.destroy(), background="#640000", foreground="red", activebackground="red", activeforeground="#640000", font=("Times New Roman", 20), width=15)
        leave_button.pack(anchor="center", side="bottom", pady=200)

def start_timer():
    if seconds[0] > 0:
        seconds[0] -= 1
        time_label.config(text=f"Осталось времени: {seconds[0]//60}:{seconds[0]%60}")
        root.after(1000, start_timer)
    else:
        timer_finished[0] = True

first_minigame(); start_timer()

root.mainloop()

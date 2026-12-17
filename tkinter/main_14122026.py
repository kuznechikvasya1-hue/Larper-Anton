import tkinter as tk
root = tk.Tk()

labeler = tk.Label(root, height= 3, justify="left")
labeler.grid(columnspan=4)
identer = 0
result = [0]
operators = ['-', '+', '*', '/', '.', '0', '=']
text_fin = ['']

def calcul(symbol):
    labeler.config(foreground="black")
    text_fin[0] += str(symbol)
    labeler.config(text=f"{text_fin[0]}")

def fin_calcul():
    flag_a_dumb = False
    try: 
        try: fin_result = eval(text_fin[0])
        except SyntaxError:
            raise ZeroDivisionError
    except ZeroDivisionError:
        flag_a_dumb = True
    if fin_result == 67:
        flag_a_dumb = True
        labeler.config(foreground="red", text="НЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕЕТ")
    if flag_a_dumb == True:
        text_fin[0] = ''
    else:
        labeler.config(text=f"{fin_result}")

for x in range (3):
    for y in range(3):
        identer += 1
        butt = tk.Button(root, width=9, height= 2, text=f"{identer}", command=lambda n=identer: calcul(n))
        butt.grid(column=y, row=x+1)
for r in range(4):
    butt = tk.Button(root, width=9, height= 2, text=f"{operators[r]}", command=lambda op=r: calcul(operators[op]))
    butt.grid(column=4, row=r+1)

for t in range(2):
    butt = tk.Button(root, width=9, height= 2, text=f"{operators[t+4]}", command=lambda op=t+4: calcul(operators[op]))
    butt.grid(column=t, row=4)

fin_button = tk.Button(root, width=9, height=2, text="=", command=fin_calcul)
fin_button.grid(column=2, row=4)

root.mainloop()
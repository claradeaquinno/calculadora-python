from tkinter import *


cor1 = "#3b3b3b"
cor2 = "#feffff"
cor3 = "#38576b"
cor4 = "#ECEFF1"
cor5 = "#FFAB40"

janela = Tk()
janela.title("Calculadora")
janela.geometry("320x430")
janela.config(bg=cor1)
janela.resizable(False, False)


frame_tela = Frame(janela, width=320, height=70, bg=cor3)
frame_tela.grid(row=0, column=0)

tela = Entry(
    frame_tela,
    bg=cor3,
    fg=cor2,
    bd=0,
    font=("Arial 22 bold"),
    justify=RIGHT,
    insertbackground=cor2
)
tela.place(x=8, y=15, width=304, height=40)  


operadores = set(["+", "-", "*", "/", "%"])

def entrar_valores(valor):
    atual = tela.get()

   
    if valor in operadores and atual and atual[-1] in operadores:
        tela.delete(len(atual)-1, END)

  
    if valor in operadores - {"-"} and atual == "":
        return

    tela.insert(END, valor)

def calcular():
    try:
        expressao = tela.get().replace("%", "/100")
        resultado = eval(expressao)
        if isinstance(resultado, float) and resultado.is_integer():
            resultado = int(resultado)
        tela.delete(0, END)
        tela.insert(0, str(resultado))
    except Exception:
        tela.delete(0, END)
        tela.insert(0, "Erro")

def limpar():
    tela.delete(0, END)

def apagar():
    atual = tela.get()
    tela.delete(len(atual)-1, END)


frame_corpo = Frame(janela, width=320, height=360, bg=cor1)
frame_corpo.grid(row=1, column=0)

GAP = 5
BTN_W = 72
BTN_H = 65

def pos(col, row):
    return col * (BTN_W + GAP) + GAP, row * (BTN_H + GAP) + GAP


Button(frame_corpo, command=limpar, text="C",
       bg=cor4, font=("Arial 14 bold"), relief=RAISED, overrelief=RIDGE
       ).place(x=GAP, y=GAP, width=BTN_W*2+GAP, height=BTN_H)

x, y = pos(2, 0)
Button(frame_corpo, command=lambda: entrar_valores("%"), text="%",
       bg=cor4, font=("Arial 14 bold"), relief=RAISED, overrelief=RIDGE
       ).place(x=x, y=y, width=BTN_W, height=BTN_H)

x, y = pos(3, 0)
Button(frame_corpo, command=lambda: entrar_valores("/"), text="÷",
       bg=cor5, fg=cor2, font=("Arial 14 bold"), relief=RAISED, overrelief=RIDGE
       ).place(x=x, y=y, width=BTN_W, height=BTN_H)


for i, (val, txt) in enumerate([("7","7"),("8","8"),("9","9"),("*","×")]):
    bg = cor5 if val == "*" else cor4
    fg = cor2 if val == "*" else "black"
    x, y = pos(i, 1)
    Button(frame_corpo, command=lambda v=val: entrar_valores(v), text=txt,
           bg=bg, fg=fg, font=("Arial 14 bold"), relief=RAISED, overrelief=RIDGE
           ).place(x=x, y=y, width=BTN_W, height=BTN_H)


for i, val in enumerate(["4","5","6","-"]):
    bg = cor5 if val == "-" else cor4
    fg = cor2 if val == "-" else "black"
    x, y = pos(i, 2)
    Button(frame_corpo, command=lambda v=val: entrar_valores(v), text=val,
           bg=bg, fg=fg, font=("Arial 14 bold"), relief=RAISED, overrelief=RIDGE
           ).place(x=x, y=y, width=BTN_W, height=BTN_H)

for i, val in enumerate(["1","2","3","+"]):
    bg = cor5 if val == "+" else cor4
    fg = cor2 if val == "+" else "black"
    x, y = pos(i, 3)
    Button(frame_corpo, command=lambda v=val: entrar_valores(v), text=val,
           bg=bg, fg=fg, font=("Arial 14 bold"), relief=RAISED, overrelief=RIDGE
           ).place(x=x, y=y, width=BTN_W, height=BTN_H)

x, y = pos(0, 4)
Button(frame_corpo, command=lambda: entrar_valores("0"), text="0",
       bg=cor4, font=("Arial 14 bold"), relief=RAISED, overrelief=RIDGE
       ).place(x=x, y=y, width=BTN_W*2+GAP, height=BTN_H)

x, y = pos(2, 4)
Button(frame_corpo, command=lambda: entrar_valores("."), text=".",
       bg=cor4, font=("Arial 14 bold"), relief=RAISED, overrelief=RIDGE
       ).place(x=x, y=y, width=BTN_W, height=BTN_H)

x, y = pos(3, 4)
Button(frame_corpo, command=calcular, text="=",
       bg=cor5, fg=cor2, font=("Arial 14 bold"), relief=RAISED, overrelief=RIDGE
       ).place(x=x, y=y, width=BTN_W, height=BTN_H)

janela.mainloop()
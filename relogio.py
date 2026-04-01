from tkinter import *
from time import strftime

def atualizar_relogio():
    horario_atual = strftime("%H:%M:%S")
    rotulo_relogio.config(text=horario_atual)
    rotulo_relogio.after(1000, atualizar_relogio)

janela = Tk()
janela.configure(bg='Black')
janela.title("Relógio digital")

rotulo_relogio = Label(
    janela,
    font=("7-segment", 50),
    background='Black',
    foreground='red'
)

rotulo_relogio.pack(anchor='center')

atualizar_relogio()

janela.mainloop()
from tkinter import *
from tkinter.ttk import Style
from PIL import ImageTk, Image

import locale

# DEFINA A LOCALIDADE DO PAÍS
locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')
# CORES
cor = "#2e2d2d"
cor0 = "#feffff"
cor1 = "#223069"
cor2 = "#2D408B"
cor3 = "#374FAD"
cor4 = "#5072FA"
cor5 = "#425FCF"
cor6 = "#4D6EF1"

janela = Tk()
janela.title("Calculadora de Investimentos")
janela.geometry("400x350")
janela.configure(background=cor0)
janela.resizable(False, False)

style = Style(janela)
style.theme_use("clam")

# FRAMES ---------------------------------
frameCima = Frame(janela, width=500, height=50, bg=cor4)
frameCima.grid(row=0, column=0)

framePergunta = Frame(janela, width=450, height=100, bg=cor2)
framePergunta.grid(row=1, column=0, sticky=NSEW)

frameResultado = Frame(janela, width=300, height=310, bg=cor3)
frameResultado.grid(row=3, column=0, sticky=NSEW)

frameDia = Frame(frameResultado, width=200, height=100, bg=cor1, relief="solid")
frameDia.grid(row=0, column=0, padx=1, pady=1, sticky=NSEW)

frameSemana = Frame(frameResultado, width=200, height=100, bg=cor1, relief="solid")
frameSemana.grid(row=0, column=1, padx=1, pady=1,sticky=NSEW)

frameMes = Frame(frameResultado, width=200, height=100, bg=cor1, relief="solid")
frameMes.grid(row=1, column=0, padx=1, pady=1, sticky=NSEW)

frameTotal = Frame(frameResultado, width=200, height=100, bg=cor1, relief="solid")
frameTotal.grid(row=1, column=1, padx=1, pady=1, sticky=NSEW)

# LOGO ---------------------------------
app_img = Image.open("img/icons8-investimento-100.png")
app_img = app_img.resize((35, 35))
app_img = ImageTk.PhotoImage(app_img)

app_logo = Label(frameCima, image=app_img, text= "Calculadora de Investimentos", font=("Verdana", 14), width=350, compound= LEFT, padx=10, pady=5, anchor=CENTER, bg=cor4, fg=cor0)
app_logo.place(x=5, y=0)

l_linha = Label(frameCima, width=450, height=3,font=("Verdana 1"), bg=cor1, fg=cor0)
l_linha.place(x=0, y=48)

# FRAME PERGUNTA ---------------------------------

app_ = Label(framePergunta,text= "Investimento", font=("Verdana", 10), width=20, anchor=NW, bg=cor2, fg=cor0)
app_.place(x=50, y=15)
e_valor = Entry(framePergunta, width=10, font=('Ivy 22'), justify=CENTER, bg=cor5, fg=cor0, relief='solid')
e_valor.place(x=5, y=50)

app_ = Label(framePergunta,text= "Dias", font=("Verdana", 10), width=10, anchor=NW, bg=cor2, fg=cor0)
app_.place(x=200, y=15)
e_valor_dias = Entry(framePergunta, width=5, font=('Ivy 22'), justify=CENTER, bg=cor5, fg=cor0, relief='solid')
e_valor_dias.place(x=174, y=50)

app_ = Label(framePergunta,text= "Porcentagem %", font=("Verdana", 10), width=15, anchor=NW, bg=cor2, fg=cor0)
app_.place(x=260, y=15)
e_valor_porcentagem = Entry(framePergunta, width=5, font=('Ivy 22'), justify=CENTER, bg=cor5, fg=cor0, relief='solid')
e_valor_porcentagem.place(x=270, y=50)

# CRIANDO A FUNÇÃO PARA CALCULAR
def calcular_lucro(event):

    try:
        investimento_inicial = float(e_valor.get())
        dias_de_investimento = int(e_valor_dias.get())
        retorno_garantido = float(e_valor_porcentagem.get())

        retorno_diario = retorno_garantido / 100 / dias_de_investimento

        lucro_diario = investimento_inicial * retorno_diario
        lucro_semanal = lucro_diario * 7
        lucro_mensal = lucro_diario * 30
        lucro_total = investimento_inicial * (1 + retorno_garantido / 100)

        app_dia['text'] = locale.currency(lucro_diario, symbol=True, grouping=True)
        app_semana['text'] = locale.currency(lucro_semanal, symbol=True, grouping=True)
        app_mes['text'] = locale.currency(lucro_mensal, symbol=True, grouping=True)
        app_total['text'] = locale.currency(lucro_total, symbol=True, grouping=True)

    except ValueError as e:
        pass

# FRAME RESULTADO ---------------------------------

# DIÁRIO
app_ = Label(frameDia,text= "Lucro Diário", width=15, font=("Verdana", 11), anchor=CENTER, bg=cor1, fg=cor0)
app_.place(x=20, y=7)

app_dia= Label(frameDia, text="", width=10, anchor=CENTER, font=("Verdana", 15), bg=cor1, fg=cor0)
app_dia.place(x=20, y=35)

# SEMANAL
app_ = Label(frameSemana,text= "Lucro Semanal", width=15, font=("Verdana", 11), anchor=CENTER, bg=cor1, fg=cor0)
app_.place(x=20, y=7)

app_semana= Label(frameSemana, text="", width=10, anchor=CENTER, font=("Verdana", 15), bg=cor1, fg=cor0)
app_semana.place(x=20, y=35)

# MENSAl
app_ = Label(frameMes,text= "Lucro Mensal", width=15, font=("Verdana", 11), anchor=CENTER, bg=cor1, fg=cor0)
app_.place(x=20, y=7)

app_mes= Label(frameMes, text="", width=10, anchor=CENTER, font=("Verdana", 15), bg=cor1, fg=cor0)
app_mes.place(x=20, y=35)

# TOTAL
app_ = Label(frameTotal,text= "Lucro Total", width=15, font=("Verdana", 11), anchor=CENTER, bg=cor1, fg=cor0)
app_.place(x=20, y=7)

app_total= Label(frameTotal, text="", width=10, anchor=CENTER, font=("Verdana", 15), bg=cor1, fg=cor0)
app_total.place(x=20, y=35)

# VINCULAR O EVENTO KEYRELEASE AO WIDGET ENTRY E CHAME A FUNÇÃO CALCULA_LUCRO
e_valor.bind("<KeyRelease>", calcular_lucro)
e_valor_dias.bind("<KeyRelease>", calcular_lucro)
e_valor_porcentagem.bind("<KeyRelease>", calcular_lucro)


janela.mainloop()

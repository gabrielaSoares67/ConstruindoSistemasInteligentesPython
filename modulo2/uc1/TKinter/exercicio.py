#EX1
""" import tkinter as tk

janela = tk.Tk()

janela.title("Minha Aplicação")
janela.geometry("300x200")
janela.resizable(False, False)

rotulo = tk.Label(janela, text="Olá, mundo!")
rotulo.pack(expand=True)

janela.mainloop() """

#Ex2
""" import tkinter as tk

contador = 0

def contar():
    global contador
    contador += 1
    resultado.config(text=f"Cliques: {contador}")

janela = tk.Tk()

janela.title("Contador de cliques")
janela.geometry("300x200")

resultado = tk.Label(janela, text="Cliques: 0")
resultado.pack(pady=20)

botao = tk.Button(
    janela,
    text="Clique aqui",
    command=contar
)
botao.pack()

janela.mainloop()

 """

#Ex3
""" import tkinter as tk

def cadastrar():
    nome = entrada_nome.get()
    idade = entrada_idade.get()
    email = entrada_email.get()

    if nome == "" or idade == "" or email == "":
        resultado.config(text="Preencha todos os campos!")
    else:
        resultado.config(
            text=f"Nome: {nome}\nIdade: {idade}\nE-mail: {email}"
        )

janela = tk.Tk()

janela.title("Cadastro")
janela.geometry("350x250")

tk.Label(janela, text="Nome:").grid(row=0, column=0, padx=10, pady=5)
entrada_nome = tk.Entry(janela)
entrada_nome.grid(row=0, column=1)

tk.Label(janela, text="Idade:").grid(row=1, column=0, padx=10, pady=5)
entrada_idade = tk.Entry(janela)
entrada_idade.grid(row=1, column=1)

tk.Label(janela, text="E-mail:").grid(row=2, column=0, padx=10, pady=5)
entrada_email = tk.Entry(janela)
entrada_email.grid(row=2, column=1)

botao = tk.Button(janela, text="Cadastrar", command=cadastrar)
botao.grid(row=3, column=0, columnspan=2, pady=10)

resultado = tk.Label(janela, text="")
resultado.grid(row=4, column=0, columnspan=2)

janela.mainloop() """

#Ex4
""" import tkinter as tk

def calcular(operacao):
    try:
        n1 = float(entrada1.get())
        n2 = float(entrada2.get())

        if operacao == "+":
            resultado = n1 + n2

        elif operacao == "-":
            resultado = n1 - n2

        elif operacao == "*":
            resultado = n1 * n2

        elif operacao == "/":
            if n2 == 0:
                saida.config(text="Não é possível dividir por zero!")
                return
            resultado = n1 / n2

        saida.config(text=f"Resultado: {resultado}")

    except ValueError:
        saida.config(text="Digite valores válidos!")

janela = tk.Tk()

janela.title("Calculadora simples")
janela.geometry("350x250")

tk.Label(janela, text="Primeiro valor:").pack()
entrada1 = tk.Entry(janela)
entrada1.pack()

tk.Label(janela, text="Segundo valor:").pack()
entrada2 = tk.Entry(janela)
entrada2.pack()

tk.Button(janela, text="+", command=lambda: calcular("+")).pack(side="left", padx=15)
tk.Button(janela, text="-", command=lambda: calcular("-")).pack(side="left")
tk.Button(janela, text="*", command=lambda: calcular("*")).pack(side="left")
tk.Button(janela, text="/", command=lambda: calcular("/")).pack(side="left")

saida = tk.Label(janela, text="Resultado:")
saida.pack(pady=30)

janela.mainloop() """

#Ex5
import tkinter as tk

class Personagem:
    def __init__(self, nome, classe, nivel, vida):
        self.nome = nome
        self.classe = classe
        self.nivel = nivel
        self.vida = vida

    def __str__(self):
        return f"{self.nome} - {self.classe} - Nível {self.nivel} - Vida {self.vida}"


personagens = []

def cadastrar():
    nome = entrada_nome.get()
    classe = entrada_classe.get()
    nivel = entrada_nivel.get()
    vida = entrada_vida.get()

    if nome == "" or classe == "" or nivel == "" or vida == "":
        resultado.config(text="Preencha todos os campos!")
    else:
        try:
            nivel = int(nivel)
            vida = int(vida)

            if nivel <= 0 or vida <= 0:
                resultado.config(text="Nível e vida devem ser positivos!")
                return

            personagem = Personagem(nome, classe, nivel, vida)

            personagens.append(personagem)

            lista.config(
                text="\n".join(str(p) for p in personagens)
            )

            resultado.config(text="Personagem cadastrado!")

        except ValueError:
            resultado.config(text="Nível e vida devem ser números inteiros!")


janela = tk.Tk()

janela.title("Cadastro de personagens")
janela.geometry("450x400")

tk.Label(janela, text="Nome:").pack()
entrada_nome = tk.Entry(janela)
entrada_nome.pack()

tk.Label(janela, text="Classe:").pack()
entrada_classe = tk.Entry(janela)
entrada_classe.pack()

tk.Label(janela, text="Nível:").pack()
entrada_nivel = tk.Entry(janela)
entrada_nivel.pack()

tk.Label(janela, text="Pontos de vida:").pack()
entrada_vida = tk.Entry(janela)
entrada_vida.pack()

tk.Button(
    janela,
    text="Cadastrar personagem",
    command=cadastrar
).pack(pady=10)

resultado = tk.Label(janela, text="")
resultado.pack()

lista = tk.Label(janela, text="")
lista.pack(pady=10)

janela.mainloop()
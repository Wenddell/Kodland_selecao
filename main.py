import tkinter as tk # Importação da Bib Tkinter, chamando de tk
import random # Para gerar o pedra, papel e tesoura. 
from PIL import Image, ImageTk # Bib Pillow para as imagens 

# Criação da janela principal 
janela = tk.Tk() # constroi a tela
janela.title("Pedra, Papel e Tesoura")
janela.geometry("600x500") 
janela.resizable(False, False)

# Background
# Coloquei o Try/Except só pra praticar a programação, mas poderia ter sido feito sem ele :)
try: 
    img_original = Image.open("fundo.png")

    # Redimensionando o tamanho 
    img_fundo_ajuste = img_original.resize((600,500))
    img_fundo_tk = ImageTk.PhotoImage(img_fundo_ajuste)

    # Label que contem o BG 
    label_fundo = tk.Label(janela, image=img_fundo_tk)

    #Ajuste da posição do BG
    label_fundo.place(x=0, y=0)

except FileNotFoundError:
    print("Aviso: Arquivo 'fundo.png' não encontrado. O jogo rodará com fundo padrão.")
    janela.configure(bg="#f0f0f0") # Fundo cinza claro de segurança


# Titulo do Jogo
texto_titulo = tk.Label(janela, text="Pedra, Papel e Tesoura", font=("Helvetica",20,"bold"))
texto_titulo.pack(pady=20) #pack coloca o texto na tela e o pady cria os espaços em cima e embaixo 

# Placar 
texto_placar = tk.Label(janela, text="Você 0 x 0 Computador", font=("Helvetica", 16))
texto_placar.pack(pady=20)

# Mensagem de resultado 
texto_resultado = tk.Label(janela, text="Faça sua escolha para jogar!", font=("Helvica", 14, "italic"))
texto_resultado.pack(pady=20)

# Variaveis do placar
pontos_voce = 0
pontos_pc = 0

# Pontuação
def jogar(sua_escolha):
    global pontos_voce, pontos_pc 
    
    opcoes = ["pedra", "papel", "tesoura"]
    escolha_pc = random.choice(opcoes)
    
    if sua_escolha == escolha_pc:
        resultado = f"Empate! O PC também escolheu {escolha_pc}."
        cor = "black"
    elif (sua_escolha == "pedra" and escolha_pc == "tesoura") or \
         (sua_escolha == "papel" and escolha_pc == "pedra") or \
         (sua_escolha == "tesoura" and escolha_pc == "papel"):
        resultado = f"Você ganhou! O PC escolheu {escolha_pc}."
        cor = "green"
        pontos_voce += 1
    else:
        resultado = f"Você perdeu! O PC escolheu {escolha_pc}."
        cor = "red"
        pontos_pc += 1
        
    # Exibição do placar 
    texto_resultado.config(text=resultado, fg=cor)
    texto_placar.config(text=f"Você {pontos_voce} x {pontos_pc} Computador")

# Carregando e ajustando as imagens 
img_pedra = Image.open("pedra.png").resize((128,128))
img_pedra_tk = ImageTk.PhotoImage(img_pedra)

img_papel = Image.open("papel.png").resize((128, 128))
img_papel_tk = ImageTk.PhotoImage(img_papel)

img_tesoura = Image.open("tesoura.png").resize((128, 128))
img_tesoura_tk = ImageTk.PhotoImage(img_tesoura)

# Box para deixar os botões lado a lado 
frame_botoes = tk.Frame(janela)
frame_botoes.pack(pady=20)

#Botões (clicamos no botão, colocamos a imagem nele e removemos a borda)
btn_pedra = tk.Button(frame_botoes, image=img_pedra_tk, borderwidth=0, cursor="hand2", command=lambda: jogar("pedra")) #Command serve pra avisar a sua escolha em relação a imagem selecionada
btn_pedra.pack(side=tk.LEFT, padx=15) #side=tk.LEFT alinha eles lado a lado. padx dá um espaço entre eles.

btn_papel = tk.Button(frame_botoes, image=img_papel_tk, borderwidth=0, cursor="hand2", command=lambda: jogar("papel"))
btn_papel.pack(side=tk.LEFT, padx=15)

btn_tesoura = tk.Button(frame_botoes, image=img_tesoura_tk, borderwidth=0, cursor="hand2", command=lambda: jogar("tesoura"))
btn_tesoura.pack(side=tk.LEFT, padx=15)


# Mantendo a janela aberta 
janela.mainloop()
import tkinter as tk
from lexer import Lexer
from parser import Parser

def enviar_mensagem(event=None):
    user_msg = entrada.get()
    if not user_msg.strip():
        return

    adicionar_balao("Você", user_msg, "lightblue", "e")
    entrada.delete(0, tk.END)

    simulated_chat = f"user: {user_msg}"
    lexer = Lexer(simulated_chat)
    tokens = lexer.tokenize()
    parser = Parser(tokens)
    respostas = parser.parse()

    for sender, resposta in respostas:
        adicionar_balao("Frog 🐸", resposta, "lightgreen", "w")

def adicionar_balao(remetente, texto, cor, lado):
    frame_msg = tk.Frame(chat_area, bg="#f0f0f0")
    label = tk.Label(frame_msg, text=f"{remetente}: {texto}", bg=cor, font=("Arial", 12), wraplength=400, justify="left", padx=10, pady=5)
    label.pack(anchor=lado, padx=10, pady=2)
    frame_msg.pack(fill="x", anchor=lado)
    chat_canvas.update_idletasks()
    chat_canvas.yview_moveto(1)

# Janela principal
janela = tk.Tk()
janela.title("Frog 🐸 - Chat com Balões")
janela.configure(bg="#e6f2ff")

# Área de rolagem
chat_canvas = tk.Canvas(janela, bg="#f0f0f0", height=400, width=500)
scrollbar = tk.Scrollbar(janela, command=chat_canvas.yview)
chat_canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
chat_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

chat_area = tk.Frame(chat_canvas, bg="#f0f0f0")
chat_canvas.create_window((0, 0), window=chat_area, anchor="nw")

def ajustar_scroll(event):
    chat_canvas.configure(scrollregion=chat_canvas.bbox("all"))

chat_area.bind("<Configure>", ajustar_scroll)

# Campo de entrada
entrada = tk.Entry(janela, width=40, font=("Arial", 12))
entrada.pack(side=tk.LEFT, padx=(10, 0), pady=(0, 10))
entrada.bind("<Return>", enviar_mensagem)

# Botão de enviar
botao_enviar = tk.Button(janela, text="Enviar", command=enviar_mensagem, bg="#cce6ff", font=("Arial", 10))
botao_enviar.pack(side=tk.LEFT, padx=10, pady=(0, 10))

janela.mainloop()
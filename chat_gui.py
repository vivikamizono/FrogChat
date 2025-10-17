import tkinter as tk
from lexer import Lexer
from parser import Parser

# Estado inicial
modo_atual = "noturno"

# Cores por modo
cores = {
    "claro": {
        "BG_JANELA": "#e6f2ff",
        "BG_CHAT": "#ffffff",
        "COR_USER": "#d0eaff",
        "COR_FROG": "#d0ffd6",
        "COR_TEXTO": "#000000",
        "COR_ENTRADA": "#ffffff",
        "COR_BOTAO": "#cce6ff"
    },
    "noturno": {
        "BG_JANELA": "#1e1e1e",
        "BG_CHAT": "#2e2e2e",
        "COR_USER": "#3a3a3a",
        "COR_FROG": "#4a4a4a",
        "COR_TEXTO": "#ffffff",
        "COR_ENTRADA": "#2e2e2e",
        "COR_BOTAO": "#3a3a3a"
    }
}

def aplicar_estilo():
    estilo = cores[modo_atual]
    janela.configure(bg=estilo["BG_JANELA"])
    chat_canvas.configure(bg=estilo["BG_CHAT"])
    chat_area.configure(bg=estilo["BG_CHAT"])
    entrada.configure(bg=estilo["COR_ENTRADA"], fg=estilo["COR_TEXTO"], insertbackground=estilo["COR_TEXTO"])
    botao_enviar.configure(bg=estilo["COR_BOTAO"], fg=estilo["COR_TEXTO"])
    botao_modo.configure(bg=estilo["COR_BOTAO"], fg=estilo["COR_TEXTO"])

def alternar_modo():
    global modo_atual
    modo_atual = "claro" if modo_atual == "noturno" else "noturno"
    aplicar_estilo()

def enviar_mensagem(event=None):
    user_msg = entrada.get()
    if not user_msg.strip():
        return

    estilo = cores[modo_atual]
    adicionar_balao("Você", user_msg, estilo["COR_USER"], "e")
    entrada.delete(0, tk.END)

    simulated_chat = f"user: {user_msg}"
    lexer = Lexer(simulated_chat)
    tokens = lexer.tokenize()
    parser = Parser(tokens, modo_atual)
    respostas = parser.parse()

    for sender, resposta in respostas:
        adicionar_balao(sender, resposta, estilo["COR_FROG"], "w")

def adicionar_balao(remetente, texto, cor, lado):
    estilo = cores[modo_atual]
    frame_msg = tk.Frame(chat_area, bg=estilo["BG_CHAT"])
    label = tk.Label(
        frame_msg,
        text=f"{remetente}: {texto}",
        bg=cor,
        fg=estilo["COR_TEXTO"],
        font=("Arial", 12),
        wraplength=400,
        justify="left",
        padx=10,
        pady=5
    )
    label.pack(anchor=lado, padx=10, pady=2)
    frame_msg.pack(fill="x", anchor=lado)
    chat_canvas.update_idletasks()
    chat_canvas.yview_moveto(1)

# Janela principal
janela = tk.Tk()
janela.title("Frog 🐸 - Chat Interativo")

try:
    janela.iconbitmap("frog.ico")
except:
    pass

# Área de rolagem
chat_canvas = tk.Canvas(janela, height=400, width=500)
scrollbar = tk.Scrollbar(janela, command=chat_canvas.yview)
chat_canvas.configure(yscrollcommand=scrollbar.set)

scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
chat_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

chat_area = tk.Frame(chat_canvas)
chat_canvas.create_window((0, 0), window=chat_area, anchor="nw")

def ajustar_scroll(event):
    chat_canvas.configure(scrollregion=chat_canvas.bbox("all"))

chat_area.bind("<Configure>", ajustar_scroll)

# Campo de entrada
entrada = tk.Entry(janela, width=40, font=("Arial", 12))
entrada.pack(side=tk.LEFT, padx=(10, 0), pady=(0, 10))
entrada.bind("<Return>", enviar_mensagem)

# Botão de enviar
botao_enviar = tk.Button(janela, text="Enviar", command=enviar_mensagem, font=("Arial", 10))
botao_enviar.pack(side=tk.LEFT, padx=10, pady=(0, 10))

# Botão de alternar modo
botao_modo = tk.Button(janela, text="🌗 Alternar Modo", command=alternar_modo, font=("Arial", 10))
botao_modo.pack(side=tk.LEFT, padx=10, pady=(0, 10))

# Aplicar estilo inicial
aplicar_estilo()

janela.mainloop()
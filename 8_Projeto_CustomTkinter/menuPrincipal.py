
import customtkinter as ctk
from PIL import Image
import calculadora
import cotacaoFrete

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.geometry("400x550")
janela.resizable(False, False)
janela.title("Menu do Sistema")

imagem = ctk.CTkImage(
    dark_image=Image.open("logo.png"),
    size=(250, 130)
)

visualizar = ctk.CTkLabel(janela, image=imagem, text="")
visualizar.pack(pady=10)

titulo = ctk.CTkLabel(
    janela,
    text="Menu",
    font=("Roboto", 35, "bold")
)
titulo.pack(pady=5)

botao = ctk.CTkButton(
    janela,
    text="Calculadora",
    font=("Roboto", 15, "bold"),
    width=300,
    height=60,
    hover_color="#4876FF",
    command=""
)
botao.pack(pady=5)

botao = ctk.CTkButton(
    janela,
    text="Cotar Frete",
    font=("Roboto", 15, "bold"),
    width=300,
    height=60,
    fg_color="#551A8B",
    hover_color="#9B30FF",
    command=""
)
botao.pack(pady=5)

botao = ctk.CTkButton(
    janela,
    text="Sair",
    font=("Roboto", 15, "bold"),
    width=300,
    height=60,
    fg_color="#CD0000",
    hover_color="#FF0000",
    command=janela.destroy
)
botao.pack(pady=5)

def abrir_calculadora():
    calculadora.janela.mainloop()


def abrir_frete():
    cotacaoFrete.janela.mainloop()

janela.mainloop()
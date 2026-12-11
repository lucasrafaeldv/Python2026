
import customtkinter as ctk
from PIL import Image
import calculadora
import cotacaoFrete


def main():

    FUNDO = "#080D1A"
    AZUL = "#00D9FF"
    ROXO = "#A855F7"
    BRANCO = "#F1F5F9"

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    janela = ctk.CTk()
    janela.geometry("430x650")
    janela.resizable(False, False)
    janela.title("Menu Principal | Sistema")
    janela.configure(fg_color=FUNDO)

    # LOGO

    frame_logo = ctk.CTkFrame(
        janela,
        fg_color="#111C30",
        border_color=ROXO,
        border_width=2,
        corner_radius=20,
        width=230,
        height=125
    )
    frame_logo.pack(pady=(25, 15))
    frame_logo.pack_propagate(False)

    imagem = ctk.CTkImage(
        dark_image=Image.open("logo.png"),
        size=(200, 105)
    )

    visualizar = ctk.CTkLabel(
        frame_logo,
        image=imagem,
        text=""
    )
    visualizar.pack(expand=True)

    # TÍTULO

    titulo = ctk.CTkLabel(
        janela,
        text="PAINEL PRINCIPAL",
        font=("Roboto", 27, "bold"),
        text_color=AZUL
    )
    titulo.pack(pady=(10, 5))

    subtitulo = ctk.CTkLabel(
        janela,
        text="SELECIONE UMA FUNCIONALIDADE",
        font=("Roboto", 11, "bold"),
        text_color="#8795B0"
    )
    subtitulo.pack(pady=5)

    # CARTÃO DOS BOTÕES

    frame = ctk.CTkFrame(
        janela,
        fg_color="#101A2D",
        border_color="#263B5C",
        border_width=1,
        corner_radius=20
    )
    frame.pack(padx=30, pady=25, fill="x")

    # CALCULADORA

    botao_calculadora = ctk.CTkButton(
        frame,
        text="▣   CALCULADORA",
        font=("Roboto", 16, "bold"),
        width=320,
        height=65,
        fg_color="#087EA4",
        hover_color="#00A8CC",
        text_color=BRANCO,
        corner_radius=12,
        command=abre_calculadora
    )
    botao_calculadora.pack(pady=(25, 12))

    # COTAÇÃO DE FRETE

    botao_frete = ctk.CTkButton(
        frame,
        text="✈   COTAÇÃO DE FRETE",
        font=("Roboto", 16, "bold"),
        width=320,
        height=65,
        fg_color=ROXO,
        hover_color="#7E22CE",
        text_color=BRANCO,
        corner_radius=12,
        command=abre_cotacao_frete
    )
    botao_frete.pack(pady=12)

    # SAIR

    botao_sair = ctk.CTkButton(
        frame,
        text="✕   SAIR DO SISTEMA",
        font=("Roboto", 15, "bold"),
        width=320,
        height=55,
        fg_color="#9F1239",
        hover_color="#E11D48",
        text_color=BRANCO,
        corner_radius=12,
        command=lambda: fechar_janela(janela)
    )
    botao_sair.pack(pady=(12, 25))

    # RODAPÉ

    rodape = ctk.CTkLabel(
        janela,
        text="SISTEMA • PAINEL DE CONTROLE",
        font=("Roboto", 10, "bold"),
        text_color="#64748B"
    )
    rodape.pack(pady=10)

    janela.mainloop()


def fechar_janela(janela):
    janela.destroy()


def abre_calculadora():
    calculadora.main()


def abre_cotacao_frete():
    cotacaoFrete.main()


if __name__ == "__main__":
    main()
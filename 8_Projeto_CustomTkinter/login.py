
import customtkinter as ctk
from PIL import Image
import menuPrincipal


def main():

    FUNDO = "#080D1A"
    AZUL = "#00D9FF"
    ROXO = "#A855F7"
    CAMPOS = "#111C30"
    BRANCO = "#F1F5F9"

    EMAIL = "tst@gmail.com"
    SENHA = "123"

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    janela = ctk.CTk()
    janela.geometry("430x650")
    janela.resizable(False, False)
    janela.title("Login | Sistema")
    janela.configure(fg_color=FUNDO)

    def valida_login():

        email_digitado = email.get()
        senha_digitada = senha.get()

        if EMAIL == email_digitado and SENHA == senha_digitada:
            janela.destroy()
            menuPrincipal.main()

        else:
            status_login.configure(
                text="LOGIN OU SENHA INCORRETOS!",
                text_color="#FF4566"
            )

    # TÍTULO

    titulo = ctk.CTkLabel(
        janela,
        text="BEM-VINDO",
        font=("Roboto", 30, "bold"),
        text_color=AZUL
    )
    titulo.pack(pady=(35, 5))

    subtitulo = ctk.CTkLabel(
        janela,
        text="ACESSE O SISTEMA",
        font=("Roboto", 12, "bold"),
        text_color="#8795B0"
    )
    subtitulo.pack(pady=5)

    # LOGO

    frame_logo = ctk.CTkFrame(
        janela,
        fg_color="#111C30",
        border_color=ROXO,
        border_width=2,
        corner_radius=20,
        width=250,
        height= 200
    )
    frame_logo.pack(pady=25)
    frame_logo.pack_propagate(False)

    imagem = ctk.CTkImage(
        dark_image=Image.open("logo.png"),
        size=(200, 200)
    )

    visualizar = ctk.CTkLabel(
        frame_logo,
        image=imagem,
        text=""
    )
    visualizar.pack(expand=True)

    # CARTÃO DE LOGIN

    frame = ctk.CTkFrame(
        janela,
        fg_color="#101A2D",
        border_color="#263B5C",
        border_width=1,
        corner_radius=20
    )
    frame.pack(padx=30, pady=10, fill="x")

    titulo_login = ctk.CTkLabel(
        frame,
        text="ENTRAR NA CONTA",
        font=("Roboto", 19, "bold"),
        text_color=AZUL
    )
    titulo_login.pack(pady=(25, 20))

    # EMAIL

    label_email = ctk.CTkLabel(
        frame,
        text="E-MAIL",
        font=("Roboto", 12, "bold"),
        text_color=BRANCO
    )
    label_email.pack(anchor="w", padx=30)

    email = ctk.CTkEntry(
        frame,
        placeholder_text="Digite seu e-mail",
        width=310,
        height=45,
        fg_color=CAMPOS,
        border_color=AZUL,
        border_width=1,
        corner_radius=10
    )
    email.pack(pady=(5, 15))

    # SENHA

    label_senha = ctk.CTkLabel(
        frame,
        text="SENHA",
        font=("Roboto", 12, "bold"),
        text_color=BRANCO
    )
    label_senha.pack(anchor="w", padx=30)

    senha = ctk.CTkEntry(
        frame,
        placeholder_text="Digite sua senha",
        show="*",
        width=310,
        height=45,
        fg_color=CAMPOS,
        border_color=AZUL,
        border_width=1,
        corner_radius=10
    )
    senha.pack(pady=(5, 15))

    # BOTÃO

    botao = ctk.CTkButton(
        frame,
        text="✦  ACESSAR SISTEMA",
        font=("Roboto", 15, "bold"),
        width=310,
        height=50,
        fg_color=ROXO,
        hover_color="#7E22CE",
        text_color=BRANCO,
        corner_radius=12,
        command=valida_login
    )
    botao.pack(pady=15)

    status_login = ctk.CTkLabel(
        frame,
        text="",
        font=("Roboto", 12, "bold")
    )
    status_login.pack(pady=(0, 15))

    rodape = ctk.CTkLabel(
        janela,
        text="SISTEMA • ACESSO RESTRITO",
        font=("Roboto", 10, "bold"),
        text_color="#64748B"
    )
    rodape.pack(pady=15)

    janela.mainloop()


if __name__ == "__main__":
    main()
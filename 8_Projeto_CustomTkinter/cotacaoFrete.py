
import customtkinter as ctk
from PIL import Image


def main():

    FUNDO = "#080D1A"
    AZUL = "#00D9FF"
    ROXO = "#A855F7"
    CAMPOS = "#111C30"
    BRANCO = "#F1F5F9"

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    janela = ctk.CTkToplevel()
    janela.geometry("920x900")
    janela.resizable(False, False)
    janela.title("Cotação de Frete")
    janela.configure(fg_color=FUNDO)

    def calcular():
        try:
            l = float(largura.get().replace(",", "."))
            a = float(altura.get().replace(",", "."))
            p = float(prof.get().replace(",", "."))
            kg = float(peso.get().replace(",", "."))

            if radio_var.get() == 0:
                raise ValueError

            if l <= 0 or a <= 0 or p <= 0 or kg <= 0:
                raise ValueError

            volume = l * a * p

            destinos = {
                1: "Congonhas-SP",
                2: "Guarulhos-SP",
                3: "Campo de Marte-SP",
                4: "Pinto Martins-CE",
                5: "Eduardo Gomes-AM"
            }

            resultado.configure(
                text=f"Volume: {volume:.3f} m³\nPeso: {kg:.2f} KG",
                text_color=AZUL
            )

            destino.configure(
                text=f"Destino: {destinos[radio_var.get()]}",
                text_color=ROXO
            )

        except ValueError:
            resultado.configure(
                text="Preencha todos os campos corretamente!",
                text_color="#FF4566"
            )

    # CABEÇALHO

    titulo = ctk.CTkLabel(
        janela,
        text="COTAÇÃO DE FRETE",
        font=("Roboto", 30, "bold"),
        text_color=AZUL
    )
    titulo.pack(pady=(15, 5))

    subtitulo = ctk.CTkLabel(
        janela,
        text="SISTEMA DE CÁLCULO E DIMENSIONAMENTO",
        font=("Roboto", 11, "bold"),
        text_color="#8795B0"
    )
    subtitulo.pack(pady=2)

    # LOGO ESTILIZADA

    frame_logo = ctk.CTkFrame(
        janela,
        fg_color="#111C30",
        border_color=ROXO,
        border_width=2,
        corner_radius=20,
        width=190,
        height=115
    )
    frame_logo.pack(pady=12)
    frame_logo.pack_propagate(False)

    imagem = ctk.CTkImage(
        dark_image=Image.open("icon_ctfrete.png"),
        size=(110, 100)
    )

    visualizar = ctk.CTkLabel(
        frame_logo,
        image=imagem,
        text=""
    )
    visualizar.pack(expand=True)

    # FRAME PRINCIPAL

    frame = ctk.CTkFrame(
        janela,
        fg_color="#101A2D",
        corner_radius=20,
        border_width=1,
        border_color="#263B5C"
    )
    frame.pack(padx=20, pady=10, fill="both", expand=True)

    # DESTINOS

    titulo = ctk.CTkLabel(
        frame,
        text="01  |  SELECIONE UM DESTINO",
        font=("Roboto", 17, "bold"),
        text_color=AZUL
    )
    titulo.pack(pady=15)

    frame_radio = ctk.CTkFrame(
        frame,
        fg_color=CAMPOS,
        corner_radius=12
    )
    frame_radio.pack(padx=15, pady=5, fill="x")

    radio_var = ctk.IntVar(value=0)

    opc_1 = ctk.CTkRadioButton(
        frame_radio,
        text="Congonhas-SP",
        variable=radio_var,
        value=1,
        fg_color=AZUL,
        hover_color=ROXO
    )
    opc_1.grid(row=0, column=0, padx=15, pady=12, sticky="w")

    opc_2 = ctk.CTkRadioButton(
        frame_radio,
        text="Guarulhos-SP",
        variable=radio_var,
        value=2,
        fg_color=AZUL,
        hover_color=ROXO
    )
    opc_2.grid(row=0, column=1, padx=15, pady=12, sticky="w")

    opc_3 = ctk.CTkRadioButton(
        frame_radio,
        text="Campo de Marte-SP",
        variable=radio_var,
        value=3,
        fg_color=AZUL,
        hover_color=ROXO
    )
    opc_3.grid(row=0, column=2, padx=15, pady=12, sticky="w")

    opc_4 = ctk.CTkRadioButton(
        frame_radio,
        text="Pinto Martins-CE",
        variable=radio_var,
        value=4,
        fg_color=AZUL,
        hover_color=ROXO
    )
    opc_4.grid(row=1, column=0, padx=15, pady=12, sticky="w")

    opc_5 = ctk.CTkRadioButton(
        frame_radio,
        text="Eduardo Gomes-AM",
        variable=radio_var,
        value=5,
        fg_color=AZUL,
        hover_color=ROXO
    )
    opc_5.grid(row=1, column=1, padx=15, pady=12, sticky="w")

    # DIMENSÕES

    titulo = ctk.CTkLabel(
        frame,
        text="02  |  DIMENSÕES DA MERCADORIA",
        font=("Roboto", 17, "bold"),
        text_color=AZUL
    )
    titulo.pack(pady=(20, 10))

    inputs_frame = ctk.CTkFrame(
        frame,
        fg_color="transparent"
    )
    inputs_frame.pack(padx=10, pady=5, fill="x")

    # LARGURA

    campo_frame = ctk.CTkFrame(
        inputs_frame,
        fg_color="transparent"
    )
    campo_frame.pack(side="left", padx=5, expand=True)

    txt_largura = ctk.CTkLabel(
        campo_frame,
        text="LARGURA (M)",
        font=("Roboto", 12, "bold"),
        text_color=BRANCO
    )
    txt_largura.pack(anchor="w", pady=5)

    largura = ctk.CTkEntry(
        campo_frame,
        placeholder_text="0.00",
        width=230,
        height=42,
        fg_color=CAMPOS,
        border_color=AZUL,
        border_width=1
    )
    largura.pack()

    # ALTURA

    campo_frame = ctk.CTkFrame(
        inputs_frame,
        fg_color="transparent"
    )
    campo_frame.pack(side="left", padx=5, expand=True)

    txt_altura = ctk.CTkLabel(
        campo_frame,
        text="ALTURA (M)",
        font=("Roboto", 12, "bold"),
        text_color=BRANCO
    )
    txt_altura.pack(anchor="w", pady=5)

    altura = ctk.CTkEntry(
        campo_frame,
        placeholder_text="0.00",
        width=230,
        height=42,
        fg_color=CAMPOS,
        border_color=AZUL,
        border_width=1
    )
    altura.pack()

    # PROFUNDIDADE

    campo_frame = ctk.CTkFrame(
        inputs_frame,
        fg_color="transparent"
    )
    campo_frame.pack(side="left", padx=5, expand=True)

    txt_prof = ctk.CTkLabel(
        campo_frame,
        text="PROFUNDIDADE (M)",
        font=("Roboto", 12, "bold"),
        text_color=BRANCO
    )
    txt_prof.pack(anchor="w", pady=5)

    prof = ctk.CTkEntry(
        campo_frame,
        placeholder_text="0.00",
        width=230,
        height=42,
        fg_color=CAMPOS,
        border_color=AZUL,
        border_width=1
    )
    prof.pack()

    # PESO

    txt_peso = ctk.CTkLabel(
        frame,
        text="03  |  PESO DA MERCADORIA (KG)",
        font=("Roboto", 15, "bold"),
        text_color=AZUL
    )
    txt_peso.pack(pady=(20, 5))

    peso = ctk.CTkEntry(
        frame,
        placeholder_text="Digite o peso em KG",
        justify="center",
        width=700,
        height=45,
        font=("Roboto", 20, "bold"),
        fg_color=CAMPOS,
        border_color=AZUL,
        border_width=1
    )
    peso.pack(pady=5)

    # BOTÃO CALCULAR

    botao = ctk.CTkButton(
        frame,
        text="✦  CALCULAR FRETE",
        font=("Roboto", 16, "bold"),
        width=700,
        height=50,
        fg_color=ROXO,
        hover_color="#7E22CE",
        text_color=BRANCO,
        corner_radius=12,
        command=calcular
    )
    botao.pack(pady=18)

    # RESULTADO

    frame_result = ctk.CTkFrame(
        frame,
        fg_color="#0B1425",
        border_color=AZUL,
        border_width=1,
        corner_radius=15
    )
    frame_result.pack(padx=15, pady=5, fill="x")

    resultado = ctk.CTkLabel(
        frame_result,
        text="AGUARDANDO CÁLCULO...",
        font=("Roboto", 18, "bold"),
        text_color=BRANCO
    )
    resultado.pack(pady=12)

    destino = ctk.CTkLabel(
        frame_result,
        text="Destino: Não selecionado",
        font=("Roboto", 15, "bold"),
        text_color=ROXO
    )
    destino.pack(pady=(0, 12))

    janela.mainloop()

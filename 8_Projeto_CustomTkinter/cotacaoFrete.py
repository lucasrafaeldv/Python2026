
import customtkinter as ctk
from PIL import Image

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

janela = ctk.CTk()
janela.geometry("820x800")
janela.resizable(False, False)
janela.title("Cotação de Frete")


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
            text_color="white"
        )

        destino.configure(
            text=f"Destino: {destinos[radio_var.get()]}"
        )

    except ValueError:
        resultado.configure(
            text="Preencha todos os campos corretamente!",
            text_color="red"
        )


titulo = ctk.CTkLabel(
    janela,
    text="COTAÇÃO DE FRETE",
    font=("Roboto", 30, "bold")
)
titulo.pack(pady=10)

imagem = ctk.CTkImage(
    dark_image=Image.open("icon_ctfrete.png"),
    size=(120, 120)
)

visualizar = ctk.CTkLabel(janela, image=imagem, text="")
visualizar.pack(pady=10)

frame = ctk.CTkFrame(janela)
frame.pack(padx=20, pady=30, fill="x")

frame_radio_lb = ctk.CTkFrame(frame)
frame_radio_lb.pack(padx=5, pady=5, fill="x")

titulo = ctk.CTkLabel(
    frame_radio_lb,
    text="SELECIONE UM DESTINO",
    font=("Roboto", 17, "bold")
)
titulo.pack(pady=10)

frame_radio = ctk.CTkFrame(frame, fg_color="transparent")
frame_radio.pack(padx=5, pady=10, fill="x")

radio_var = ctk.IntVar(value=0)

opc_1 = ctk.CTkRadioButton(
    frame_radio,
    text="Congonhas-SP",
    variable=radio_var,
    value=1
)
opc_1.pack(side="left", padx=5)

opc_2 = ctk.CTkRadioButton(
    frame_radio,
    text="Guarulhos-SP",
    variable=radio_var,
    value=2
)
opc_2.pack(side="left", padx=5)

opc_3 = ctk.CTkRadioButton(
    frame_radio,
    text="Campo de Marte-SP",
    variable=radio_var,
    value=3
)
opc_3.pack(side="left", padx=5)

opc_4 = ctk.CTkRadioButton(
    frame_radio,
    text="Pinto Martins-CE",
    variable=radio_var,
    value=4
)
opc_4.pack(side="left", padx=5)

opc_5 = ctk.CTkRadioButton(
    frame_radio,
    text="Eduardo Gomes-AM",
    variable=radio_var,
    value=5
)
opc_5.pack(side="left", padx=5)

frame_label_2 = ctk.CTkFrame(frame)
frame_label_2.pack(padx=5, pady=20, fill="x")

titulo = ctk.CTkLabel(
    frame_label_2,
    text="ESCOLHA AS DIMENSÕES",
    font=("Roboto", 17, "bold")
)
titulo.pack(pady=10)

inputs_frame = ctk.CTkFrame(frame, fg_color="transparent")
inputs_frame.pack(padx=5, pady=5, fill="x")

campo_frame = ctk.CTkFrame(inputs_frame, fg_color="transparent")
campo_frame.pack(side="left", padx=5)

txt_largura = ctk.CTkLabel(
    campo_frame,
    text="Digite a largura em Metros",
    font=("Arial", 13, "bold")
)
txt_largura.pack(anchor="w", pady=5)

largura = ctk.CTkEntry(
    campo_frame,
    placeholder_text="0.00",
    width=240,
    height=35
)
largura.pack()

campo_frame = ctk.CTkFrame(inputs_frame, fg_color="transparent")
campo_frame.pack(side="left", padx=5)

txt_altura = ctk.CTkLabel(
    campo_frame,
    text="Digite a altura em MTS",
    font=("Arial", 13, "bold")
)
txt_altura.pack(anchor="w", pady=5)

altura = ctk.CTkEntry(
    campo_frame,
    placeholder_text="0.00",
    width=240,
    height=35
)
altura.pack()

campo_frame = ctk.CTkFrame(inputs_frame, fg_color="transparent")
campo_frame.pack(side="left", padx=5)

txt_prof = ctk.CTkLabel(
    campo_frame,
    text="Digite a profundidade em MTS",
    font=("Arial", 13, "bold")
)
txt_prof.pack(anchor="w", pady=5)

prof = ctk.CTkEntry(
    campo_frame,
    placeholder_text="0.00",
    width=240,
    height=35
)
prof.pack()

frame_peso = ctk.CTkFrame(frame)
frame_peso.pack(padx=5, pady=5, fill="x")

txt_peso = ctk.CTkLabel(
    frame_peso,
    text="Digite o Peso em KG",
    font=("Arial", 13, "bold")
)
txt_peso.pack(pady=5)

peso = ctk.CTkEntry(
    frame_peso,
    placeholder_text="0.00",
    justify="center",
    width=780,
    height=50,
    font=("Arial", 30, "bold")
)
peso.pack(padx=5, pady=5)

botao = ctk.CTkButton(
    frame,
    text="CALCULAR FRETE",
    font=("Roboto", 15, "bold"),
    width=780,
    height=50,
    command=calcular
)
botao.pack(pady=15)

frame_result = ctk.CTkFrame(frame)
frame_result.pack(padx=5, pady=5, fill="x")

resultado = ctk.CTkLabel(
    frame_result,
    text="Resultado",
    font=("Arial", 20, "bold")
)
resultado.pack(pady=10)

frame_info = ctk.CTkFrame(frame)
frame_info.pack(padx=5, pady=5, fill="x")

destino = ctk.CTkLabel(
    frame_info,
    text="Destino: Não selecionado",
    font=("Arial", 15, "bold")
)
destino.pack(pady=10)

janela.mainloop()
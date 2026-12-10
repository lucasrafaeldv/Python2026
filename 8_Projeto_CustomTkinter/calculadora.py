
import customtkinter as ctk
from PIL import Image


def abrir():
    janela = ctk.CTkToplevel()
    janela.geometry("400x650")
    janela.resizable(False, False)
    janela.title("Calculadora")

    def calcula():
        try:
            valor1 = float(num1.get().replace(",", "."))
            valor2 = float(num2.get().replace(",", "."))
            oper = segmented_button_var.get()

            if oper == "+":
                resultado = valor1 + valor2
            elif oper == "-":
                resultado = valor1 - valor2
            elif oper == "X":
                resultado = valor1 * valor2
            elif oper == "/":
                resultado = valor1 / valor2
            elif oper == "RAIZ":
                resultado = valor1 ** (1 / valor2)

            status.configure(
                text=round(resultado, 6),
                text_color="white",
                font=("Roboto", 60, "bold")
            )

        except ZeroDivisionError:
            status.configure(
                text="Erro: divisão por zero!",
                text_color="red"
            )

        except ValueError:
            status.configure(
                text="Valores inválidos!",
                text_color="red"
            )

        status_tit.configure(
            text="Resultado",
            text_color="white",
            font=("Roboto", 15, "bold")
        )

    titulo = ctk.CTkLabel(
        janela,
        text="Calculadora",
        font=("Roboto", 40, "bold")
    )
    titulo.pack(pady=10)

    imagem = ctk.CTkImage(
        dark_image=Image.open("icon_calc.png"),
        size=(180, 180)
    )

    visualizar = ctk.CTkLabel(janela, image=imagem, text="")
    visualizar.pack(pady=10)

    num1 = ctk.CTkEntry(
        janela,
        placeholder_text="Digite um número",
        width=300,
        height=40
    )
    num1.pack(pady=10)

    segmented_button_var = ctk.StringVar(value="+")

    segmented_button = ctk.CTkSegmentedButton(
        janela,
        values=["X", "/", "+", "-", "RAIZ"],
        font=("Roboto", 30, "bold"),
        variable=segmented_button_var
    )
    segmented_button.pack()

    num2 = ctk.CTkEntry(
        janela,
        placeholder_text="Digite um número",
        width=300,
        height=40
    )
    num2.pack(pady=10)

    botao = ctk.CTkButton(
        janela,
        text="CALCULAR",
        font=("Roboto", 15, "bold"),
        width=300,
        height=50,
        hover_color="#000000",
        command=calcula
    )
    botao.pack(pady=20)

    status_tit = ctk.CTkLabel(janela, text="")
    status_tit.pack(pady=5)

    status = ctk.CTkLabel(janela, text="")
    status.pack()
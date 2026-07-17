import customtkinter as ctk
from tkinter import messagebox

# ==========================================
# Configurações da aplicação
# ==========================================

LARGURA_JANELA = 500
ALTURA_JANELA = 350

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("green")


# ==========================================
# Funções
# ==========================================

def classificar_imc(imc):
    if imc < 18.5:
        return "Abaixo do peso", "#3498db"
    elif imc < 25:
        return "Peso normal", "#2ecc71"
    elif imc < 30:
        return "Sobrepeso", "#f1c40f"
    elif imc < 35:
        return "Obesidade Grau I", "#e67e22"
    elif imc < 40:
        return "Obesidade Grau II", "#e74c3c"
    else:
        return "Obesidade Grau III", "#8e44ad"


def calcular_imc():
    try:
        peso = float(campo_peso.get().replace(",", "."))
        altura = float(campo_altura.get().replace(",", "."))

        if peso <= 0 or altura <= 0:
            raise ValueError

        imc = peso / (altura ** 2)

        classificacao, cor = classificar_imc(imc)

        resultado_label.configure(
            text=f"IMC: {imc:.2f}\n{classificacao}",
            text_color=cor
        )

    except ValueError:
        messagebox.showerror(
            "Erro",
            "Informe valores numéricos válidos maiores que zero."
        )


# ==========================================
# Janela principal
# ==========================================

app = ctk.CTk()
app.title("App Saúde")
app.geometry(f"{LARGURA_JANELA}x{ALTURA_JANELA}")
app.resizable(False, False)

app.iconbitmap("assets/icon_heart.ico")

# ==========================================
# Frame principal
# ==========================================

frame = ctk.CTkFrame(app)
frame.pack(expand=True, padx=20, pady=20)

# ==========================================
# Título
# ==========================================

titulo = ctk.CTkLabel(
    frame,
    text="Calculadora de IMC",
    font=("Arial", 28, "bold")
)
titulo.pack(pady=(10, 20))

# ==========================================
# Campo Peso
# ==========================================

campo_peso = ctk.CTkEntry(
    frame,
    width=250,
    height=40,
    placeholder_text="Digite seu peso (kg)"
)
campo_peso.pack(pady=8)

# ==========================================
# Campo Altura
# ==========================================

campo_altura = ctk.CTkEntry(
    frame,
    width=250,
    height=40,
    placeholder_text="Digite sua altura (m)"
)
campo_altura.pack(pady=8)

# ==========================================
# Botão
# ==========================================

botao_calcular = ctk.CTkButton(
    frame,
    text="Calcular IMC",
    command=calcular_imc,
    width=180,
    height=40,
    font=("Arial", 16, "bold")
)
botao_calcular.pack(pady=20)

app.bind("<Return>", lambda event: calcular_imc())

# ==========================================
# Resultado
# ==========================================

resultado_label = ctk.CTkLabel(
    frame,
    text="Informe seu peso e altura",
    font=("Arial", 18)
)
resultado_label.pack(pady=(5, 10))

# ==========================================
# Executar aplicação
# ==========================================

campo_peso.focus()

app.mainloop()
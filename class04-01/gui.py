import tkinter as tk
from tkinter import ttk

def change_slider (valor): #valor = string 
    valor_float = f"{float(valor):.0f}"
    label_valor_slider.config(text = f"Valor{valor_float}")

def select_combo(event):
    valor = combo_opcoes.get()
    print(valor)
    label_valor_combo.config(text = f"Estado Civil: {valor}")

root = tk.Tk()
root.title("Exemplo de Abas")
root.geometry("450x300")

# criar o notebook (conteiner)
notebook = ttk.Notebook(root)

#Criar as abas(frames)

aba1 = ttk.Frame(notebook)
aba2 = ttk.Frame(notebook)
aba3 = ttk.Frame(notebook)

# adicionar os frames ao notebook
notebook.add(aba1, text = "Cadastro")
notebook.add(aba2, text = "Consulta")
notebook.add(aba3, text = "Configurações")

#empacotar notebook
notebook.pack(pady = 10, padx=10, expand = True, fill = "both")


#widgets da aba 1
label_aba_1 = ttk.Label(aba1, text = "Formulário de Cadastro")
label_aba_1.pack(padx = 20, pady = 20)
entry_nome = ttk.Entry(aba1, width = 40)
entry_nome.pack(padx = 20, pady = 5)
btn_salvar =ttk.Button(aba1,text = "Salvar")
btn_salvar.pack(pady = 10)

#Widgets da aba2
label_aba_2 = ttk.Label(aba2, text = "Área de Consulta")
label_aba_2.pack(padx = 20, pady = 20)
btn_buscar = buscar = ttk.Button(aba2,text = "Buscar")
btn_buscar.pack(pady = 10)

#Widgets aba 3
# variavel de controle boolean
var_check = tk.BooleanVar()
var_check.set(False)
check_notification = ttk.Checkbutton(aba3, text = "Receber Notificações", variable = var_check)
check_notification.pack(padx = 20, pady = 30)
#check

# Função para dar get no valor boolean (True/False)
# ligado = check_notification.getboolean()
#Dropdown widget (Combobox)

frame_combo = ttk.LabelFrame(aba3, text = "Opções")
frame_combo.pack(padx = 10, pady = 10)

lista_estado_civil = [
    "Solteiro(a)",
    "Casado(a)",
    "Divorciado(a)",
    "Viúvo(a)"
]

combo_opcoes = ttk.Combobox(frame_combo, values = lista_estado_civil, state = "readonly")
combo_opcoes.pack(padx = 5, pady = 10)
combo_opcoes.current(0)

label_valor_combo =ttk.Label(frame_combo,text = "Estado Civil:")
label_valor_combo.pack(padx = 10, pady = 5 )
combo_opcoes.bind("<<ComboxSelected>>", select_combo)

#Função para dar get no valor string
# combo_opções.get()

frame_slider = ttk.LabelFrame(aba3, text="Ajuste de Valor")
frame_slider.pack(padx=10, pady=10)

slider = ttk.Scale(frame_slider, from_=0, to=100, orient="horizontal", command=change_slider)
slider.pack(padx=5, pady=5)

label_valor_slider = ttk.Label(frame_slider, text="Valor: 0")
label_valor_slider.pack()



root.mainloop()

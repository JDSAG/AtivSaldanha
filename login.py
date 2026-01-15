import tkinter as tk
from tkinter import messagebox

root = tk.Tk()
root.title("Tela de Cadastro")
root.geometry("450x420")

# Função para o botão
def salvar():
    messagebox.showinfo("Sucesso", "Cadastro salvo com sucesso!")

# Menu
menubar = tk.Menu(root)
root.config(menu=menubar)

# Cria o submenu
arquivo_menu = tk.Menu(menubar, tearoff=0)
menubar.add_cascade(label="Arquivo", menu=arquivo_menu)

# Adiciona as opções
arquivo_menu.add_command(label="Salvar", command=salvar)
arquivo_menu.add_command(label="Sair", command=root.quit)

# Nome
tk.Label(root, text="Nome:").place(x=20, y=20)
tk.Entry(root, width=35).place(x=100, y=20)

# Email
tk.Label(root, text="Email:").place(x=20, y=50)
tk.Entry(root, width=35).place(x=100, y=50)

# Gênero
tk.Label(root, text="Gênero:").place(x=20, y=80)
genero = tk.StringVar(value="Masculino")
tk.Radiobutton(root, text="Masculino", variable=genero, value="Masculino").place(x=100, y=80)
tk.Radiobutton(root, text="Feminino", variable=genero, value="Feminino").place(x=220, y=80)

# Interesses
tk.Label(root, text="Interesses:").place(x=20, y=110)
tk.Checkbutton(root, text="Python").place(x=100, y=110)
tk.Checkbutton(root, text="Java").place(x=220, y=110)
tk.Checkbutton(root, text="JavaScript").place(x=300, y=110)

# Cidade
tk.Label(root, text="Cidade:").place(x=20, y=140)
cidade_listbox = tk.Listbox(root, height=5, width=35)
cidade_listbox.place(x=100, y=140)
for cidade in ["Fortaleza", "São Paulo", "Rio de Janeiro", "Belo Horizonte", "Curitiba"]:
    cidade_listbox.insert(tk.END, cidade)

# Comentários
tk.Label(root, text="Comentários:").place(x=20, y=250)
tk.Text(root, height=4, width=35).place(x=100, y=250)

# Botão
tk.Button(root, text="Salvar Cadastro", command=salvar).place(x=170, y=350)

root.mainloop()
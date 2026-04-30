import tkinter as tk
from PIL import Image, ImageTk 

# Cria a janela principal
root = tk.Tk()
root.title("Login")

# Carrega a imagem
imagem = Image.open(r"C:\Users\admin\OneDrive\Estudos\Projetos\Programação\Desing\Login\Arvore.jpg")
imagem_tk = ImageTk.PhotoImage(imagem)

# Cria um rótulo (label) para exibir a imagem
label_imagem = tk.Label(root, image=imagem_tk)
label_imagem.pack()

# Inicia o loop da interface gráfica
root.mainloop()

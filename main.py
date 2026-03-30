import bcrypt
import tkinter as tk
from tkinter import messagebox

# 1. FUNÇÃO DA LÓGICA (O "Motor")
def gerar_hash(senha):
    # Transforma a string em bytes e gera o hash
    senha_bytes = senha.encode('utf-8')
    hashed = bcrypt.hashpw(senha_bytes, bcrypt.gensalt())
    return hashed

def verificar_senha(senha_digitada, hash_original):
    # Compara a senha digitada com o hash salvo
    senha_bytes = senha_digitada.encode('utf-8')
    return bcrypt.checkpw(senha_bytes, hash_original)

if __name__ == "__main__":
    senha_cadastrada = "teste123"

    #tentativa = input("Digite a senha para verificar: ")
    
    hash_salvo = gerar_hash(senha_cadastrada)
    print(f"Hash gerado: {hash_salvo}")


def acao_botao():
    senha_digitada = entrada_senha.get()
    hash_salvo = gerar_hash(senha_cadastrada)
    tentativa = senha_digitada

    if verificar_senha(senha_digitada, hash_salvo):
        messagebox.showinfo("Resultado", "Senha correta!")
        
    else:
        messagebox.showerror("Resultado", "Senha incorreta!")
    
    
    entrada_senha.delete(0, tk.END)

janela = tk.Tk()
janela.title("Verificação de Senha")
label_instrucao = tk.Label(janela, text="Digite a senha para verificar:  ")
janela.geometry("300x100")
label_instrucao.pack()
entrada_senha = tk.Entry(janela, show="*")
entrada_senha.pack()
botao_verificar = tk.Button(janela, text="verificar",command=acao_botao)
botao_verificar.pack(pady=20)
janela.mainloop()
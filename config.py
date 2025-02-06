import os
import re
import sys
import configparser
from dotenv import load_dotenv
import tkinter as tk
from tkinter import messagebox
from encerra import Encerra

PADRAO_OPENAI = r"^sk-[A-Za-z0-9]{48}$"
PADRAO_BING = r"^[0-9a-f]{32}$"

class Config:
    def __init__(self):
        if getattr(sys, "frozen", False):
            config = configparser.ConfigParser()
            config.read("config.env")
            self.bing_api_key = config.get("Keys", "BING_API_KEY")
            self.openai_api_key = config.get("Keys", "OPENAI_API_KEY")
        else:
            load_dotenv("config.env")
            self.bing_api_key = os.getenv("BING_API_KEY")
            self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.validar_existencia_de_chaves()
        self.chaves_incorretas()

    def exibe_erro_e_fecha(self, mensagem, titulo):
        # Usando Tkinter para exibir a mensagem de erro
        messagebox.showerror(titulo, mensagem)
        Encerra.encerra()

    def validar_existencia_de_chaves(self):
        if not self.openai_api_key and not self.bing_api_key:
            self.exibe_erro_e_fecha(
                f"Erro: As keys da OpenAI e do Bing não estão especificadas."
                f"\nConfigure suas chaves no arquivo config.env no mesmo "
                f"diretório do programa.", "Chaves Não Encontradas")
        elif not self.openai_api_key:
            self.exibe_erro_e_fecha(
                f"Erro: A chave da OpenAI não está "
                f"especificada.", "OpenAI Key API Not Found")
        elif not self.bing_api_key:
            self.exibe_erro_e_fecha(
                f"Erro: A chave do Bing API não está especificada.",
                  "Bing API Key Not Found")
            
    def verificar_chave_openai(self):
        return not re.match(PADRAO_OPENAI, self.openai_api_key)

    def verificar_chave_bing(self):
        return not re.match(PADRAO_BING, self.bing_api_key)

    def chaves_incorretas(self):
        if self.verificar_chave_openai() and self.verificar_chave_bing():
            self.exibe_erro_e_fecha(
                f"Erro: Ambas as chaves do Bing API e da OpenAI estão "
                f"incorretas.\nVerifique o formato das chaves e tente "
                f"novamente.", "Chaves Incorretas")
        elif self.verificar_chave_openai():
            self.exibe_erro_e_fecha(
                f"Erro: A chave da OpenAI está incorreta.",
                 "OpenAI API Key Format Error")
        elif self.verificar_chave_bing():
            self.exibe_erro_e_fecha("Erro: A chave do Bing está incorreta.", 
                                    "Bing API Key Format Error")

# Exemplo de uso do Tkinter para criação de uma janela
def criar_janela():
    root = tk.Tk()
    root.title("Configuração das Chaves")

    label = tk.Label(root, text="Por favor, configure as chaves.")
    label.pack(padx=20, pady=10)

    button = tk.Button(root, text="Fechar", command=root.quit)
    button.pack(pady=20)

    root.mainloop()

# Inicializando a classe Config
if __name__ == "__main__":
    config = Config()
    criar_janela()
import asyncio
import random
import tkinter as tk
from tkinter import messagebox, scrolledtext
from PIL import Image, ImageTk
from bing_api import BingAPI
from config import Config
from openai_api import OpenAIBOT

class Interface:
    def __init__(self):
        self.config = Config()
        self.bing_api = BingAPI()
        self.imagens_baixadas_lazy = []
        self.personagem_lazy = None
        self.idade_lazy = None
    
    @staticmethod
    def atualiza_imagem(janela, key, imagem):
        imagem.thumbnail((500, 500))
        img_tk = ImageTk.PhotoImage(imagem)
        janela[key].config(image=img_tk)
        janela[key].image = img_tk  # Mantém a referência à imagem

    async def baixar_imagens_lazy(self, idade, personagem):
        if not self.imagens_baixadas_lazy or idade != self.idade_lazy or personagem != self.personagem_lazy:
            self.imagens_baixadas_lazy = await asyncio.to_thread(self.bing_api.obter_imagem, idade, personagem)
            self.personagem_lazy = personagem
            self.idade_lazy = idade
        else:
            random.shuffle(self.imagens_baixadas_lazy)

    def enviar_mensagem(self):
        nome = self.nome_entry.get()
        idade = int(self.idade_entry.get())
        moradia = self.moradia_entry.get()
        humor = self.humor_entry.get()
        personagem = self.personagem_entry.get()
        mensagem = self.mensagem_entry.get("1.0", tk.END).strip()

        tarefa_imagens = asyncio.create_task(self.baixar_imagens_lazy(idade, personagem))
        instancia_conversa = OpenAIBOT(nome, idade, moradia, humor, personagem, mensagem)
        resposta = instancia_conversa.enviar_prompt(self.historico)
        self.historico += f" {nome} diz e/ou fez: {mensagem} e {personagem} respondeu e/ou fez, então {nome} diz e/ou faz:"
        
        self.resposta_text.insert(tk.END, f"{personagem.upper()}:\n{resposta}\n\n")
        asyncio.run(tarefa_imagens)

        for indice, imagem in enumerate(self.imagens_baixadas_lazy):
            self.atualiza_imagem(self.janela, f"imagem{indice+1}", imagem)
            if indice >= 1:
                break

    def limpar_campos(self):
        self.nome_entry.delete(0, tk.END)
        self.idade_entry.delete(0, tk.END)
        self.moradia_entry.delete(0, tk.END)
        self.humor_entry.delete(0, tk.END)
        self.personagem_entry.delete(0, tk.END)
        self.mensagem_entry.delete("1.0", tk.END)

    def sair(self):
        self.janela.quit()

    def criar_janela(self):
        self.janela = tk.Tk()
        self.janela.title("Personagem Virtual - by René - Versão ALPHA3.1")
        
        # Layout da interface
        self.nome_label = tk.Label(self.janela, text="Qual o seu nome?")
        self.nome_label.pack()
        self.nome_entry = tk.Entry(self.janela)
        self.nome_entry.pack()

        self.idade_label = tk.Label(self.janela, text="Qual a sua idade?")
        self.idade_label.pack()
        self.idade_entry = tk.Entry(self.janela)
        self.idade_entry.pack()

        self.moradia_label = tk.Label(self.janela, text="Onde você mora?")
        self.moradia_label.pack()
        self.moradia_entry = tk.Entry(self.janela)
        self.moradia_entry.pack()

        self.humor_label = tk.Label(self.janela, text="Como você está se sentindo agora?")
        self.humor_label.pack()
        self.humor_entry = tk.Entry(self.janela)
        self.humor_entry.pack()

        self.personagem_label = tk.Label(self.janela, text="Com quem você quer falar?")
        self.personagem_label.pack()
        self.personagem_entry = tk.Entry(self.janela)
        self.personagem_entry.pack()

        self.mensagem_label = tk.Label(self.janela, text="Escreva a mensagem (diga ou pergunte algo):")
        self.mensagem_label.pack()
        self.mensagem_entry = scrolledtext.ScrolledText(self.janela, width=50, height=10)
        self.mensagem_entry.pack()

        self.enviar_button = tk.Button(self.janela, text="Enviar mensagem ou pergunta", command=self.enviar_mensagem)
        self.enviar_button.pack()

        self.limpar_button = tk.Button(self.janela, text="Limpar", command=self.limpar_campos)
        self.limpar_button.pack()

        # Imagens
        self.imagem1 = tk.Label(self.janela)
        self.imagem1.pack()
        self.imagem2 = tk.Label(self.janela)
        self.imagem2.pack()

        self.resposta_label = tk.Label(self.janela, text="Resposta:")
        self.resposta_label.pack()
        self.resposta_text = scrolledtext.ScrolledText(self.janela, width=50, height=10)
        self.resposta_text.pack()

        self.sair_button = tk.Button(self.janela, text="Sair", command=self.sair)
        self.sair_button.pack()

        self.historico = ""

    async def main(self):
        self.criar_janela()
        self.janela.mainloop()

    async def run(self):
        await self.main()

async def run_interface():
    interface = Interface()
    await interface.run()
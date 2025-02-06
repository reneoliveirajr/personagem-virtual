from openai import OpenAI
from config import Config
import tkinter as tk
from tkinter import messagebox
import openai

class OpenAIBOT:
    def __init__(self, nome, idade, moradia, humor, personagem, mensagem):
        self.nome = nome
        self.idade = idade
        self.moradia = moradia
        self.humor = humor
        self.personagem = personagem
        self.mensagem = mensagem
        config = Config()
        self.openai_api_key = config.openai_api_key
        self.client = OpenAI(api_key=self.openai_api_key)  # Instancia o client aqui

    def gerar_prompt(self, historico):
        self.TRECHO_FINAL_PROMPT = (
            f"Qual seria a sua resposta ou ação, como o(a) {self.personagem} "
            f"responderia em primeira pessoa?"
        )
        anamnase = (
            f"ChatGPT, suponha que você seja o(a) {self.personagem}. Você "
            f"deve responder, conversar ou interagir como ele(a) faria, "
            f"usando o jeito de falar ou agir dele(a) ({self.personagem})."
            f"Considere que quem lhe emite a mensagem, pergunta ou age é "
            f"alguém chamado(a) {self.nome}, que tem {self.idade} anos de "
            f"idade, responda de forma adequada para a idade dele(a). "
            f"{self.nome} mora em {self.moradia} e está se sentindo "
            f"{self.humor}."
        )
        prompt = f"{anamnase} {historico} {self.mensagem} {self.TRECHO_FINAL_PROMPT}"
        return prompt

    def enviar_prompt(self, historico):
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",  # ou outro modelo desejado
                messages=[
                    {"role": "system", "content": "Você é um assistente virtual."},
                    {"role": "user", "content": self.gerar_prompt(historico)}
                ],
                temperature=0.3,
                max_tokens=216,
                top_p=0.6,
                frequency_penalty=0.3,
                presence_penalty=0.9
            )
            resposta = response.choices[0].message.content.strip()
            return resposta
        except openai.OpenAIError as erro:
            self.exibe_erro(f"Erro ao conversar com o personagem!\n\n\nErro: {erro}", "OpenAIError")

    def exibe_erro(self, mensagem, titulo):
        root = tk.Tk()
        root.withdraw()  # Esconde a janela principal
        messagebox.showerror(titulo, mensagem)  # Exibe o popup de erro
        root.quit()  # Fecha o tkinter após o erro ser mostrado
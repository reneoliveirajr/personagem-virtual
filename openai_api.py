import FreeSimpleGUI as sg
from openai import OpenAI

from config import Config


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
        self.client = OpenAI(api_key=self.openai_api_key)

    def gerar_prompt(self, historico):
        anamnase = (
            f"Você é o(a) {self.personagem}. "
            f"Responda, converse ou interaja como ele(a) faria, "
            f"usando o jeito de falar ou agir dele(a). "
            f"Considere que quem lhe envia a mensagem é "
            f"{self.nome}, que tem {self.idade} anos e "
            f"responda de forma adequada para a idade dele(a). "
            f"{self.nome} mora em {self.moradia} e está se sentindo "
            f"{self.humor}. "
            f"Histórico recente: {historico}"
        )
        return anamnase

    def enviar_prompt(self, historico):
        try:
            response = self.client.chat.completions.create(
                model="gpt-5-nano-2025-08-07",
                messages=[
                    {"role": "system", "content": self.gerar_prompt(historico)},
                    {"role": "user", "content": self.mensagem}
                ],
                temperature=0.8,  # máxima criatividade para simulação de personagens
                max_tokens=400,  # respostas mais longas e ricas em detalhes
                top_p=0.95,  # máxima variedade de respostas
                frequency_penalty=0.6,  # evitar repetições e fórmulas
                presence_penalty=0.7,  # encorajar abordagens criativas
            )
            resposta = response.choices[0].message.content.strip()
            return resposta
        except Exception as erro:
            sg.popup(f"Erro ao conversar com o personagem!\n\n\nErro: {erro}", title="OpenAIError")
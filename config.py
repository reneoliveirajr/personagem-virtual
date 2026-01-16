import os
import re
import sys
import configparser

from dotenv import load_dotenv
import FreeSimpleGUI as sg

from encerra import Encerra


PADRAO_OPENAI = r"^sk-[A-Za-z0-9_-]+$"

class Config:
    def __init__(self):
        if getattr(sys, "frozen", False):
            config = configparser.ConfigParser()
            config.read("config.env")
            self.openai_api_key = config.get("Keys", "OPENAI_API_KEY")
        else:
            load_dotenv("config.env")
            self.openai_api_key = os.getenv("OPENAI_API_KEY")
        self.validar_existencia_de_chaves()
        self.chaves_incorretas()

    def exibe_erro_e_fecha(self, mensagem, titulo):
        sg.popup(mensagem, title=titulo)
        Encerra.encerra()

    def validar_existencia_de_chaves(self):
        if not self.openai_api_key:
            self.exibe_erro_e_fecha(
                f"Erro: A chave da OpenAI não está especificada."
                f"\nConfigure sua chave no arquivo config.env no mesmo "
                f"diretório do programa.", "OpenAI Key API Not Found")

    def verificar_chave_openai(self):
        return not re.match(PADRAO_OPENAI, self.openai_api_key)

    def chaves_incorretas(self):
        if self.verificar_chave_openai():
            self.exibe_erro_e_fecha(
                f"Erro: A chave da OpenAI está incorreta."
                f"\nVerifique o formato da chave e tente novamente.",
                "OpenAI API Key Format Error")
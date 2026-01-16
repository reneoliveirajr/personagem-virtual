from io import BytesIO
import requests
import random

from PIL import Image
import FreeSimpleGUI as sg
from duckduckgo_search import DDGS


class DuckDuckGoAPI:
    def __init__(self):
        self.ddgs = DDGS()
        
    def obter_imagem(self, idade, personagem):
        try:
            results = self.ddgs.images(
                keywords=personagem,
                max_results=15,
                size="medium",
                type="photo"
            )
            
            imagens_obtidas = []
            
            if not results:
                sg.popup(
                    f"Nenhuma imagem encontrada para '{personagem}'.",
                    title="Sem Resultados"
                )
                return []
            
            for resultado in results:
                try:
                    image_url = resultado.get('image')
                    if not image_url:
                        continue
                    
                    response = requests.get(image_url, stream=True, timeout=10)
                    response.raise_for_status()
                    
                    dados_da_imagem = BytesIO()
                    for chunk in response.iter_content(chunk_size=8192):
                        dados_da_imagem.write(chunk)
                    dados_da_imagem.seek(0)
                    
                    imagem = Image.open(dados_da_imagem)
                    
                    if imagem.mode in ('RGBA', 'LA', 'P'):
                        imagem = imagem.convert('RGB')
                    
                    imagens_obtidas.append(imagem)
                    
                    if len(imagens_obtidas) >= 10:
                        break
                        
                except requests.exceptions.RequestException as erro:
                    print(f"Erro ao baixar imagem: {erro}")
                    continue
                except IOError as erro:
                    print(f"Erro ao processar imagem: {erro}")
                    continue
                except Exception as erro:
                    print(f"Erro inesperado: {erro}")
                    continue
            
            if not imagens_obtidas:
                sg.popup(
                    f"Não foi possível baixar nenhuma imagem para '{personagem}'.\n"
                    f"Tente novamente.",
                    title="Erro nas Imagens"
                )
            
            return imagens_obtidas
            
        except Exception as erro:
            sg.popup(
                f"Erro na busca de imagens!\n\n"
                f"Erro: {erro}\n\n"
                f"A aplicação continuará funcionando sem imagens.",
                title="Falha na Busca de Imagens"
            )
            return []
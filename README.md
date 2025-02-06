# personagem-virtual
"Personagem Virtual" é um programa em Python que simula conversas interativas com personagens. Usando ChatGPT e Bing API, personaliza respostas com base nas características do personagem e do interlocutor. Desfrute da experiência lúdica com imagens dos personagens.

# imagens

E se você  pudesse perguntar para Guido Van Rossum o que ele acha de ser simulado em um programa de Python usando Inteligência Artificial?

![Personagem-Virtual-Screenshot-01-Guido-Van-Rossum](https://i.imgur.com/IPXsRxN.jpeg)


E se você pudesse mandar uma cantada furada para Yael Shelbia?

![Personagem-Virtual-Screenshot-02-Yael-Shelbia](https://i.imgur.com/PHXhhOD.jpeg)


E se você pudesse conversar com Jesus Cristo pelo seu PC?

![Personagem-Virtual-Screenshot-06-Jesus](https://i.imgur.com/zyaQ00U.jpeg)

# Desenvolvimento Atual

No momento só estou trabalhando em melhorias da versão ALPHA 3.1

[![Quality gate](https://sonarcloud.io/api/project_badges/quality_gate?project=reneoliveirajr_personagem-virtual)](https://sonarcloud.io/summary/new_code?id=reneoliveirajr_personagem-virtual)

# Guia de Instalação e Execução do Personagem Virtual

## Pré-requisitos

1. **Instalar Python 3.11**:

   ```bash
   sudo apt update
   sudo apt install python3.11 python3.11-venv python3.11-dev
   ```

2. **Instalar dependências**:

   ```bash
   pip3 install -r requirements.txt
   ```

3. **Instalar `tkinter`** (necessário para o Pillow):

   ```bash
   sudo apt install python3-tk
   ```

4. **Verificar instalação do `tkinter`**:

   ```bash
   python3 -m tkinter
   ```

   (Se uma janela aparecer, está correto.)

## Rodar o projeto

```bash
python3 main.py
```
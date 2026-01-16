# Personagem Virtual

<div align="center">

![Personagem Virtual Logo](https://img.shields.io/badge/Personagem-Virtual-blue?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.13+-green?style=for-the-badge&logo=python)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-v0.1.0_alpha-orange?style=for-the-badge)

</div>

## 📝 Descrição

**"Personagem Virtual"** é um programa em Python que simula conversas interativas com personagens reais ou fictícios. Utilizando as APIs do ChatGPT e DuckDuckGo, o sistema personaliza respostas com base nas características do personagem e do interlocutor, proporcionando uma experiência imersiva com imagens dinâmicas.

## ✨ Funcionalidades Principais

- 🤖 **Conversas Inteligentes**: Interação com personagens usando IA ChatGPT (GPT-5 Nano)
- 🖼️ **Imagens Dinâmicas**: Busca automática de imagens dos personagens via DuckDuckGo (grátis)
- 👶 **Personalização**: Respostas adaptadas para idade, humor e localização
- 📝 **Histórico de Chat**: Salva e exibe conversas anteriores
- 🎨 **Interface Intuitiva**: Interface gráfica amigável com FreeSimpleGUI
- ⚡ **Alto Desempenho**: Arquitetura assíncrona moderna

## 🚀 Instalação e Configuração

### Pré-requisitos

- Python 3.13 ou superior
- Gerenciador de pacotes `uv` (recomendado)

### Instalação Rápida

```bash
# Clone o repositório
git clone https://github.com/reneoliveirajr/personagem-virtual.git
cd personagem-virtual

# Opção 1: Com uv (recomendado)
pip install uv
uv sync

# Opção 2: Com pip tradicional
pip install -r requirements.txt
```

### Configuração das APIs

1. **Obtenha a chave de API:**
   - [OpenAI API Key](https://platform.openai.com/api-keys)

2. **Configure o arquivo `config.env`:**

```env
[Keys]
OPENAI_API_KEY=sk-sua_chave_openai_aqui
```

3. **Sobre imagens:**
   - O sistema usa **DuckDuckGo** para buscar imagens (grátis, sem API key)
   - Não é necessário configurar acesso para imagens

4. **Verifique o formato da chave:**
   - OpenAI: `sk-[caracteres alfanuméricos e underscores]`

## 🎮 Como Usar

### Execução

```bash
# Com uv (recomendado)
uv run python main.py

# Ou com Python tradicional
python main.py
```

### Interface do Usuário

1. **Configuração Inicial:**
   - Digite seu nome, idade e localização
   - Selecione seu humor atual

2. **Conversa com Personagens:**
   - Escolha um personagem (ex: "Guido Van Rossum", "Jesus Cristo", etc.)
   - Digite sua mensagem no campo de texto
   - Clique em "Enviar" ou pressione Enter

3. **Recursos Adicionais:**
   - Veja imagens dos personagens durante a conversa
   - Acesse o histórico de conversas anteriores
   - Configure diferentes personagens e perfis

## 📁 Estrutura do Projeto

```
personagem-virtual/
├── main.py              # Ponto de entrada principal
├── interface.py         # Interface gráfica (FreeSimpleGUI)
├── config.py           # Gerenciamento de configurações
├── openai_api.py       # Integração com ChatGPT
├── duckduckgo_api.py   # Busca de imagens DuckDuckGo
├── encerra.py          # Utilitários de limpeza
├── config.env          # Arquivo de configuração (API key)
├── pyproject.toml      # Configuração do projeto Python
├── requirements.txt     # Dependências para pip
└── uv.lock            # Lock de dependências
```

## 🔧 Tecnologias Utilizadas

- **Linguagem**: Python 3.13+
- **Interface**: FreeSimpleGUI (alternativa open-source ao PySimpleGUI)
- **IA**: OpenAI GPT-5 Nano API
- **Imagens**: DuckDuckGo Search (grátis)
- **Processamento**: Pillow (PIL)
- **Assincronia**: asyncio
- **Gerenciador**: uv package manager

## 📸 Screenshots

### Exemplos de Uso

E se você pudesse perguntar para Guido Van Rossum o que ele acha de ser simulado em um programa de Python usando Inteligência Artificial?

![Personagem-Virtual-Screenshot-01-Guido-Van-Rossum](https://i.imgur.com/IPXsRxN.jpeg)

E se você pudesse mandar uma cantada furada para Yael Shelbia?

![Personagem-Virtual-Screenshot-02-Yael-Shelbia](https://i.imgur.com/PHXhhOD.jpeg)

E se você pudesse conversar com Jesus Cristo pelo seu PC?

![Personagem-Virtual-Screenshot-06-Jesus](https://i.imgur.com/zyaQ00U.jpeg)

## 🐛 Troubleshooting

### Problemas Comuns

1. **Erro: "No module named 'FreeSimpleGUI'"**
   ```bash
   uv add FreeSimpleGUI
   ```

2. **Erro: "API key inválida"**
   - Verifique se as chaves estão corretas no arquivo `config.env`
   - Confirme o formato das chaves

3. **Erro: "Python not found"**
   - Instale Python 3.13+ em [python.org](https://python.org)

4. **Imagens não carregam**
   - Verifique sua conexão com a internet
   - Confirme se a chave da API Bing está ativa

### Logs e Debug

O aplicativo exibe mensagens de erro detalhadas em popups. Para mais informações, verifique o console.

## 🚧 Desenvolvimento Atual

No momento só estou trabalhando em melhorias da versão v0.1.0-alpha

[![Quality gate](https://sonarcloud.io/api/project_badges/quality_gate?project=reneoliveirajr_personagem-virtual)](https://sonarcloud.io/summary/new_code?id=reneoliveirajr_personagem-virtual)

## 🤝 Contribuição

Contribuições são bem-vindas! Por favor:

1. Fork este repositório
2. Crie uma branch para sua feature (`git checkout -b feature/nova-funcionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/nova-funcionalidade`)
5. Abra um Pull Request

## 📄 Licença

Este projeto está licenciado sob a Licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

## 👨‍💻 Autor

**René Oliveira Junior**
- GitHub: [@reneoliveirajr](https://github.com/reneoliveirajr)

---

<div align="center">

**⭐ Se este projeto te ajudou, deixe uma estrela! ⭐**

</div>
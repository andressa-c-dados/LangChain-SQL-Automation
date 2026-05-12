# LangChain SQL Automation: Inteligência Artificial Aplicada a Dados Relacionais

Este projeto demonstra a implementação de um agente de inteligência artificial capaz de interagir com bancos de dados relacionais (MySQL) utilizando linguagem natural. Através da biblioteca **LangChain**, o sistema traduz perguntas do usuário em queries SQL precisas e extrai insights diretamente da base de dados.

## 🚀 Objetivo
Facilitar a extração de informações de bancos de dados complexos para usuários não técnicos, garantindo que a IA compreenda o esquema das tabelas e as relações entre os dados sem a necessidade de escrita manual de código SQL.

## 🛠️ Tecnologias e Ferramentas
* **Linguagem:** Python
* **Framework de IA:** LangChain
* **Banco de Dados:** MySQL (Dataset clássico 'Chinook')
* **Ambiente:** Ambiente virtual (venv) em Windows 11
* **Segurança:** Gestão de credenciais sensíveis via variáveis de ambiente (.env)

## 📊 O Banco de Dados (Dataset Chinook)
Para validar o agente, utilizei o banco de dados **Chinook**, que representa uma loja de mídia digital (músicas, artistas, álbuns e vendas). O agente é capaz de responder perguntas como:
* "Quantos artistas existem na base de dados?"
* "Qual é o álbum mais vendido?"
* "Liste os 5 clientes que mais gastaram na loja."

## ⚙️ Como Executar o Projeto
1. Clone o repositório.
2. Crie e ative seu ambiente virtual (`venv`).
3. Instale as dependências: `pip install -r requirements.txt`.
4. Configure o arquivo `.env` com suas chaves da OpenAI e credenciais do MySQL (veja o `.env.example`).
5. Execute o notebook `main.ipynb` ou o script `main.py`.

## 🛡️ Boas Práticas de Engenharia de Dados
* **Segurança da Informação:** O arquivo `.env` contendo chaves de API e senhas de banco de dados foi devidamente ignorado pelo Git, seguindo padrões de segurança.
* **Reprodutibilidade:** Inclusão do arquivo `requirements.txt` para garantir que o ambiente de execução possa ser replicado com precisão.

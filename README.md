# Stellarcraft Web Scraper

Projeto de **Web Scraping em Python** desenvolvido para extração de dados estruturados de uma página de produto fictícia, utilizando **Requests** e **BeautifulSoup**, com geração automática de arquivo JSON.

---

## 📌 Sobre o Projeto

Este projeto foi desenvolvido como parte de um **desafio técnico de Web Scraping**.

O objetivo foi acessar uma página HTML, extrair informações relevantes do produto, tratar os dados obtidos e gerar um arquivo JSON estruturado com todas as informações coletadas.

Durante o desenvolvimento foram aplicados conceitos importantes de backend e manipulação de dados utilizando Python.

---

## 🚀 Tecnologias Utilizadas

- Python 3
- Requests
- BeautifulSoup4
- JSON

---

## 📂 Dados Extraídos

O scraper realiza a coleta das seguintes informações:

- Título do produto
- Marca
- Categorias
- Descrição
- Variantes / SKUs
- Preço atual
- Preço antigo
- Disponibilidade
- Especificações técnicas
- Avaliações de usuários
- Nota média das avaliações
- URL do produto

---

## 🛠️ Como Executar o Projeto

### 1. Clone o repositório

```bash
git clone https://github.com/fabiofariasss/stellarcraft-web-scraper.git
```

### 2. Entre na pasta do projeto

```bash
cd stellarcraft-web-scraper
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Execute o script

```bash
python src/main.py
```

---

## 📄 Saída do Projeto

Após a execução, será gerado automaticamente o arquivo:

```text
data/produto.json
```

Contendo todos os dados extraídos da página em formato JSON estruturado.

---

## 📚 Conceitos Praticados

Este projeto envolveu o uso dos seguintes conceitos:

- Requisições HTTP com Requests
- Parsing de HTML com BeautifulSoup
- Seletores CSS
- Extração de atributos HTML
- Tratamento e limpeza de dados
- Estruturas de dados em Python
- Loops e condicionais
- Serialização JSON
- Web Scraping

---

## 🎯 Objetivo do Desafio

Compreender como páginas web estruturam informações em HTML e como extrair, tratar e organizar esses dados programaticamente utilizando Python.

---

## 👨‍💻 Autor

Desenvolvido por **Fábio Henrique Santos Farias**.

Linkedin: https://www.linkedin.com/in/fabio-farias-221076274
# Bibliotecas que nós instalamos manualmente
from bs4 import BeautifulSoup
import requests

# Bibliotecas nativas do Python
import json

# URL do site
url = 'https://infosimples.com/vagas/desafio/stellarcraft/product.html'

# Objeto contendo a resposta final
resposta_final = {}

# Faz o request
response = requests.get(url)

# Parse do responses
parsed_html = BeautifulSoup(response.content, 'html.parser')

# Vamos pegar o título do produto, na tag H1, com ID "product_title"
resposta_final['title'] = parsed_html.select_one('h1#product_title').get_text(strip=True)

# Brand
resposta_final['brand'] = parsed_html.select_one('.product-brand').get_text(strip=True)

# Categories
# Array de strings
categorias = []

elementos_categorias = parsed_html.select('.breadcrumb-bar nav a')

for categoria in elementos_categorias:
    categorias.append(categoria.get_text(strip=True))

resposta_final['categories'] = categorias

# Description
descricao = parsed_html.select('#tab-description p')

texto_descricao = []

for paragrafo in descricao:
    texto_descricao.append(paragrafo.get_text(strip=True))

resposta_final['description'] = ' '.join(texto_descricao)

# SKUs
skus = []

elementos_skus = parsed_html.select('.variant-btn')

for sku in elementos_skus:

    nome = sku.select_one('.vname').get_text(strip=True)

    preco_atual = sku.get('data-price')

    preco_antigo = sku.get('data-old-price')

    disponivel = 'unavailable' not in sku.get('class', [])

    # Tratamento do preço atual
    if preco_atual:

        preco_atual = (preco_atual.replace('R$', '').replace('.', '').replace(',', '.').strip())

        preco_atual = float(preco_atual)

    else:
        preco_atual = None

    # Tratamento do preço antigo
    if preco_antigo:

        preco_antigo = (preco_antigo.replace('R$', '').replace('.', '').replace(',', '.').strip())

        preco_antigo = float(preco_antigo)

    else:
        preco_antigo = None

    skus.append({
        'name': nome,
        'current_price': preco_atual,
        'old_price': preco_antigo,
        'available': disponivel
    })

resposta_final['skus'] = skus

# Specifications
specifications = []

elementos_specs = parsed_html.select('.specs-table tr')

for spec in elementos_specs:

    label = spec.select_one('td:first-child')
    value = spec.select_one('td:last-child')

    if label and value:

        specifications.append({
            'label': label.get_text(strip=True),
            'value': value.get_text(strip=True)
        })

resposta_final['specification'] = specifications

# Reviews
reviews = []

elementos_reviews = parsed_html.select('.review-card')

for review in elementos_reviews:

    nome = review.select_one('.reviewer-name').get_text(strip=True)

    data = review.select_one('.reviewer-date').get_text(strip=True)

    estrelas = review.select_one('.review-stars').get_text(strip=True)

    texto = review.select_one('.review-text').get_text(strip=True)

    score = estrelas.count('★')

    reviews.append({
        'name': nome,
        'date': data,
        'score': score,
        'text': texto
    })

resposta_final['reviews'] = reviews

# Review Average Score
media_reviews = parsed_html.select_one('.avg-score').get_text(strip=True)

resposta_final['reviews_average_score'] = float(media_reviews)

# Url
resposta_final['url'] = url

# Gera string JSON com a resposta final
json_resposta_final = json.dumps(resposta_final, indent=4, ensure_ascii=False)

# Salva o arquivo JSON com a resposta final
with open('src/data/produto.json', 'w', encoding='utf-8') as arquivo_json:
    arquivo_json.write(json_resposta_final)

print('Arquivo produto.json salvo com sucesso!')
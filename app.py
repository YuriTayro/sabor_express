import requests
import json
url = 'https://guilhermeonrails.github.io/api-restaurantes/restaurantes.json'

response = requests.get(url)

#print(response)

if response.status_code == 200:

    dados_json = response.json() # retorna o json em formato de lista de dicionários contendo todos os restaurantes

    #print(dados_json)

    dados_restaurante = {} # Dicionário para armazenar os dados dos restaurantes

    for item in dados_json:

        nome_restaurante = item['Company'] # Pega o nome de cada restaurante

        if nome_restaurante not in dados_restaurante:
            dados_restaurante[nome_restaurante] = [] #cria uma chave com o nome do restaurante. Ex: "McDonalds": []

        dados_restaurante[nome_restaurante].append({
            "item": item['Item'],
            "price": item['price'],
            "description": item['description']
        })

        # Depois disso, dados_restaurante vai ficar assim:
        # {
        #   "McDonalds": [
        #     {
        #       "item": "Big Mac",
        #       "price": 5.99,
        #       "description": "Sanduíche de carne bovina com queijo, alface e molho especial."
        #     },
        #     ...
        #   ],
        #   ...
        # }

else:
    print(f'Erro ao fazer a requisição: {response.status_code}')
for restaurante, dados in dados_restaurante.items(): #desempacotamento de tuplas
    nome_do_arquivo = f'{restaurante}.json'
    with open(nome_do_arquivo, 'w') as arquivo_restaurante:
        json.dump(dados, arquivo_restaurante, indent=4)
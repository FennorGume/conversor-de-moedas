# Conversor de moedas
import requests
import os

# Moedas > BRL (R$)
urlUSD = 'https://hexarate.paikama.co/api/rates/latest/USD?target=BRL'
urlEUR = 'https://hexarate.paikama.co/api/rates/latest/EUR?target=BRL'

# Função para entrega do valor
def cotacao(url):
    resposta = requests.get(url).json()
    out = resposta.get('data').get('mid')
    return out

while True:
    entrada = input('Digite a moeda:(USD/EUR) ("S" para sair). ').upper()

    if entrada.startswith('S'):
        break

    if entrada == 'USD':
        os.system('cls')
        print(f'O Dolar está neste exato momento R${cotacao(urlUSD):.2f}')

    elif entrada == 'EUR':
        os.system('cls')
        print(f'O Euro está neste exato momento R${cotacao(urlEUR):.2f}')
    
    else:
        os.system('cls')
        print('Entrada invalida.')
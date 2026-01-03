import pandas as pd
import json
import random
from datetime import datetime, timedelta

# --- 1. GERAÇÃO DE DADOS ---
PRODUTOS = [
    ("Mouse Óptico Gamer", "Periféricos", 89.90),
    ("Teclado Mecânico RGB", "Periféricos", 350.00),
    ("Monitor LED 27 polegadas", "Hardware", 1250.00),
    ("Placa de Vídeo RTX 4060", "Hardware", 2899.99),
    ("Notebook Core i7", "Computadores", 4500.00),
    ("SSD 1TB NVMe", "Hardware", 499.00),
    ("Webcam Full HD", "Periféricos", 150.00),
    ("Roteador Dual Band Wi-Fi 6", "Redes", 320.00),
    ("Pacote Office 365 (1 ano)", "Software", 299.00),
    ("Headset Wireless", "Periféricos", 199.90)
]

REGIOES = ["Sudeste", "Sul", "Nordeste", "Norte", "Centro-Oeste"]
PAGAMENTOS = ["Cartão de Crédito", "Pix", "Boleto", "Débito"]
DATA_INICIO = datetime(2025, 11, 1)
NUM_VENDAS = 250

vendas = []
for i in range(1, NUM_VENDAS + 1):
    produto_info = random.choice(PRODUTOS)
    produto_nome, categoria, preco_unitario = produto_info
    quantidade = random.randint(1, 4)
    valor_total = round(preco_unitario * quantidade, 2)
    dias_simulados = i // 4
    data_venda = DATA_INICIO + timedelta(days=dias_simulados)
    venda = {
        "id_venda": i,
        "data_venda": data_venda.strftime("%Y-%m-%d"),
        "regiao": random.choice(REGIOES),
        "produto": produto_nome,
        "categoria": categoria,
        "quantidade": quantidade,
        "preco_unitario": preco_unitario,
        "valor_total": valor_total,
        "metodo_pagamento": random.choice(PAGAMENTOS)
    }
    vendas.append(venda)

# Salva o JSON
with open('techhub_vendas.json', 'w', encoding='utf-8') as f:
    json.dump(vendas, f, indent=4, ensure_ascii=False)

# --- 2. ANÁLISE COM PANDAS ---
df = pd.read_json('techhub_vendas.json')

print("\n--- FATURAMENTO TOTAL POR CATEGORIA ---")
faturamento = df.groupby('categoria')['valor_total'].sum().sort_values(ascending=False)
print(faturamento)

print("\n--- PRODUTO MAIS VENDIDO (VOLUME) POR REGIÃO ---")
vendas_regiao_prod = df.groupby(['regiao', 'produto'])['quantidade'].sum()
indice_maximo = vendas_regiao_prod.groupby(level=0).idxmax()
produtos_mais_vendidos = vendas_regiao_prod.loc[indice_maximo]
print(produtos_mais_vendidos)


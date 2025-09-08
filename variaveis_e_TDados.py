# Módulo | Python: Variáveis & tipos de dados

# Google Colab

print("Olá mundo!")

valor_total_vendas_a = 12000.00
qtd_total_vendas_a = 12.48
ticket_medio_b = 1500.00
valor_total_vendas_b = 10500.00
qtd_total_vendas_c = 15.00
valor_total_vendas_c = 46134.30

ticket_medio_a = valor_total_vendas_a / qtd_total_vendas_a

qtd_total_vendas_b_calc = valor_total_vendas_b / ticket_medio_b

ticket_medio_c_calc = valor_total_vendas_c / qtd_total_vendas_c

print(f'\nExercício 2 - Números:')
print(f'Ticket Médio (A): {ticket_medio_a:.2f}')
print(f'Quantidade Total Vendas (B): {qtd_total_vendas_b_calc:.0f}')
print(f'Ticket Médio (C): {ticket_medio_c_calc:.2f}')

cancao = 'Ouvir o som que vem de dentro é a melhor canção.'
noticia = 'A taxa Selic subiu para 13,75% em 2023, impactando a economia.'

print(f'\nExercício 3 - Strings:')
print(f'Original: {cancao}')
print(f'Maiúsculas: {cancao.upper()}')
print(f'Minúsculas: {cancao.lower()}')
print(f'Substituindo: {cancao.replace("melhor", "mais linda")}')

import re

selic_match = re.search(r'(\d+,\d+)%', noticia)
ano_match = re.search(r'em (\d{4})', noticia)

selic = selic_match.group(1) if selic_match else 'Não encontrada'
ano = ano_match.group(1) if ano_match else 'Não encontrado'

print(f'Taxa Selic: {selic}')
print(f'Ano: {ano}')

a = False
b = True

x = not a and b

print(f'\nExercício 4 - Booleanos:')
print(f'O valor de x é: {x}')

![Descrição da Imagem](https://polijunior.com.br/wp-content/uploads/2024/07/python_hero_image.png)


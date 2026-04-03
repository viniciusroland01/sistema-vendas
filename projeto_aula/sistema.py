vendas = []
lista_produtos = {}
vendedores = {}
relatorio = []
total_geral = 0 
historicos_vendedores = {}
quantidade_vendedor = {}
melhor_vendedor = ''
maior_venda = 0

with open('vendas.txt', 'r') as arquivo:
    for linha in arquivo:
        dados = linha.strip().split(',')
        venda = {
            'id_venda': int(dados[0]),
            'id_produto': int(dados[1]),
            'quantidade': int(dados[2]),
            'id_vendedor': int(dados[3])
        }
        vendas.append(venda)

with open('produtos.txt', 'r') as arquivo:
    for linha in arquivo:
        dados = linha.strip().split(',')
        print(dados)
        id_produto = int(dados[0])
        nome = dados[1]
        preco_produto = float(dados[2])

        lista_produtos[id_produto] = {
            'nome' : nome,
            'preco' : preco_produto
        }

with open('vendedor.txt', 'r') as arquivo:
    for linha in arquivo:
        dados = linha.strip().split(',')
        id_vendedor = int(dados[0])
        nome = dados [1]

        vendedores[id_vendedor] = {
            'nome':nome
        }
        
for venda in vendas:
    id_vendedor = venda['id_vendedor']
    id_produto = venda['id_produto']
    quantidade = venda['quantidade']

    nome_vendedor = vendedores[id_vendedor]['nome']
    nome_produto = lista_produtos[id_produto]['nome']
    preco = lista_produtos[id_produto]['preco']

    total = quantidade * preco
    total_geral += total

    relatorio.append (f'{nome_vendedor}  |  {nome_produto}  |  {quantidade}  |  {total}')

    if nome_vendedor not in historicos_vendedores:
        historicos_vendedores[nome_vendedor] = 0
    historicos_vendedores[nome_vendedor] += total

    if nome_vendedor not in quantidade_vendedor:
        quantidade_vendedor[nome_vendedor] = 0
    quantidade_vendedor[nome_vendedor] += quantidade

for vendedor in historicos_vendedores:
    if historicos_vendedores[vendedor] > maior_venda:
        maior_venda = historicos_vendedores[vendedor]
        melhor_vendedor = vendedor
print(melhor_vendedor)


with open('relatorio.txt', 'w') as arquivo : 
    arquivo.write('Relatório de vendas\n')
    arquivo.write('\n')

    for linha in relatorio:
        arquivo.write(linha + '\n')

    arquivo.write('\n')
    arquivo.write(f'Total Geral : {total_geral}\n')
    arquivo.write(f'Melhor vendedor : {melhor_vendedor}\n')

        
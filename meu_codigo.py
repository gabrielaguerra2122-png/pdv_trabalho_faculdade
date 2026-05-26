Produtos= {
    'JJJ888': {'nome':'Cafeteira Expressa', #partes dos cadastros
          'valor':500,
          'estoque':8},
'HW2TT': {'nome':'Kit de Panelas de ceramica(4 peças)',
          'valor':2000,
          'estoque':3},
'SS986': {'nome':'Kit de bolo(4 peças)',
          'valor':300,
          'estoque':1},
'EKJDD7': {'nome':'aspirador de pó',
          'valor':4000,
          'estoque':5 }};
def realizar_novo_cadastro():
    nv = int(input('Deseja cadastrar um novo produto?(1-SIM OU 2-NAO): '))
    codigo_adi = None #caixinha vazia

    if nv == 1:
        codigo = input('Digite o codigo do produto: ')
        nome = input('Digite o nome do produto: ')
        valor = float(input('Digite o valor do produto: '))
        estoque = int(input('Digite o estoque do produto: '))

        Produtos[codigo] = { #esse é um dos pulos, eu peguei o dicionario principal e criei uma nova variavel onde, se o cliente cadastrar um novo produto, o codigo fica onde esta [codigo], e assim como os outros produtos ele fica cadastrado com o nome, valor e estoque.
            'nome': nome,
            'valor': valor,
            'estoque': estoque
        }

        print(f'Produto {nome} cadastrado com sucesso!')
        codigo_adi = codigo #eu peguei a caixa vazia e dei o valor do codigo novo cadastrado pelo cliente

    else:
        print('Retornando as compras com os cadastrados!!')

    return codigo_adi #é como se o return enviasse a nova informação(codigo) para todo o sistema, pra agora ele saber oq tem la no novo codigo depois de utilizar a funcao
    
new_vend=[]
def novo_vendedor_cadastro():
    global new_vend #esse global garantiu que os novos vendedores(e la embaixo os clientes ne) cadastrados sejam salvos permanentemente nas listas principais do programa e nao sumir quando a funçaõ acabar
    print('Se voce é um vendedor nao cadastrado, se cadastre agora!')
    nome=str(input('Digite seu nome: '))
    login=(input('Digite o codigo que ficara guardado como seu login: '))
    new_vend.append(nome)
    new_vend.append(login)
    print(f'O vendedor {nome} foi cadastrado com sucesso!')



new_client=[]
def novo_cliente_cadastro():
    global new_client
    print('Se voce não é cadastrado, se cadastre agora!')
    nome=str(input('Digite seu nome: '))
    login=input('Digite um codigo que será so seu: ')
    new_client.append(nome)
    new_client.append(login)
    print(f'O novo cliente {nome} foi cadastrado com sucesso!')


 
    
    
    
clientes={'KKKK23': 'Richard', #essa aqui é a identificação do cliente
'HUHG45': 'Annabella'};
def identificando_clientes():
    print('---LOGIN CLIENTE---')
    opcao= input('Ja possui cadastro? (1-SIM ou 2-NAO): ')  
    if opcao== '2':
      novo_cliente_cadastro()
      ins= input('Digite seu codigo: ')
    
    if ins in clientes or ins in new_client: #se o input tiver no clientes ele faz o comando do if
            print('Voce pode comprar, aguarde o vendedor')
            return ins
    else:
            print('Voce nao pode comprar, tente logar novamente')
            return None
    
vendedores={'IIII34': 'Shelley',
'EFHETY': 'Allan'};
def identificando_vendendor():
    print('---LOGIN VENDEDOR---')
    opcao= input('Ja possui cadastro? (1-SIM ou 2-NAO): ')
    if opcao=='2':
        novo_vendedor_cadastro()
    ins=input('Digite seu codigo: ')
   
    if ins in vendedores or ins in new_vend:
        print('Pode começar a vender, chefia')
        return ins
    else:
        print('se cadastre novamente.')
        return None
    
#hora de comprar
cliente_atual= identificando_clientes()
vendedor_atual= identificando_vendendor()
print('-'*30)
print('Agora é hora de comprar!')
print('-'*30)
carrinho=[]
total_venda=0
while True:
    print('---Adicionar Produto ao Carrinho---')
    opcao= (input('COMPRAR PRODUTO CADASTRADO OU CADASTRAR UM NOVO? (1-COMPRAR ou 2-CADASTRAR): '))
    if opcao=='2':
        realizar_novo_cadastro()
        
    
    codigo_p=input('Digite o codigo do produto(ou FIM para encerrar a compra): ')
    if codigo_p.lower()=='fim':
        break
    if codigo_p in Produtos:
        quantidade= int(input(f'Digite a quantidade desejada de {Produtos[codigo_p]['nome']}: '))
        if quantidade <= Produtos[codigo_p]['estoque']:
            #calcular agora o valor dele mais a quantidade
            valor_item= Produtos[codigo_p]['valor'] * quantidade
            #vou adicionar as informações ao carrinho
            carrinho.append({'codigo': codigo_p,
                             'nome': Produtos[codigo_p]['nome'],
                            'quantidade': quantidade,
                            'valor total': valor_item})
            #com isso eu tenho que somar o valor da venda com o valor total do dia
            total_venda+= valor_item
            #e agora eu tenho que atualizar o estoque ne
            Produtos[codigo_p]['estoque']-= quantidade
            print(f'{quantidade} x {Produtos[codigo_p]['nome'] } adicionado ao carrinho!')
        else:
            #se o estoque nao for suficiente
            print(f'Estoque insuficiente. So temos {Produtos[codigo_p]['estoque']} unidades.')
            #e se tbm nao existir nos cadastrados
    else:
        print('Produto nao encontrado no sistema.')
        codigo_novo= realizar_novo_cadastro
        if codigo_novo is not None:# esse is is not none é tipo 'se o codigo novo nao tiver vazio, tiver mesmo algo' o if roda o print dizendo q cadastrou, mas se ele n colocou nada, a função deolve o none.
            print('Produto novo cadastrado. Digite o codigo dele novamente ai para adicionar ao carrinho.')
#finalizar a compra pelo amor
print('='*30)
print('RECIBO')
print('='*30)
#agora calcular bencao do imposto e comissao
imposto= total_venda * 0.25 #se n me engano em python usa o 0 na frente pra indicar porcentagem
comissao= total_venda * 0.05 #mesma coisa, seria igual a 5%
#agora exibir o relatorio
print(f'Total da venda: R${total_venda:.2f}') #pelo oq eu ntendi esse .2f é pra deixar o valor bonitinho, sem muito numero dps da virgula
print(f'Imposto (25%): R${imposto:.2f}')
print(f'Comissao (5%): {comissao:.2f}')
print('='*30)

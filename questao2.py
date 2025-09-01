# desenvolver app de vendas para uma loja

# print com nome e criar um menu

print('-' * 60)  # para saber o tamanho usei 'len'
print('------Bem-vindo (a) à loja de marmitas da Ana Cecília-------')
print('Cardápio'.center(60, '-'))  # center para centralizar o texto como os traços
print('-' * 60)

# criando o menu

print('---| Tamanho | Bife Acebolado(BA) | Filé de Frango(FF) |----')
print('---|    P    |       R$ 16.00     |      R$ 15.00      |----')
print('---|    M    |       R$ 18.00     |      R$ 17.00      |----')
print('---|    G    |       R$ 22.00     |      R$ 21.00      |----')
print('-' * 60)

# quando a pessoa pedir

pedido = True

# uma variavel para acumular o preço

total = 0

# criar laço de repetição caso a pessoa digite errado ele voltara com a pergunta

while pedido:

    sabor = input("Qual sabor você deseja? (BA/FF): ")
    if sabor != 'BA' and sabor != 'FF':  # se for diferente de BA e FF print como inválido

        print("Ops! Sabor inválido :/. Tente novamente.")
        continue

    tamanho = input("E qual será o tamanho? (P/M/G): ")

    if tamanho != 'P' and tamanho != 'M' and tamanho != 'G':
        print("Ops! Tamanho inválido :/. Tente novamente.")
        continue

        # definindo o preço do BA

    if sabor == 'BA':

        if tamanho == 'P':

            preco = 16

        elif tamanho == 'M':

            preco = 18

        else:

            preco = 22

            # agora do FF

    else:

        if tamanho == 'P':

            preco = 15

        elif tamanho == 'M':

            preco = 17

        else:

            preco = 21

            # aqui o print mostrando oque escolheu, tam e o preço final

    print('Você escolheu um', sabor, 'no tamanho', tamanho, ': R$', preco)

    total = total + preco

    # pergunta se deseja algo mais ainda dentro do while

    resposta = input("Deseja adicionar mais alguma coisa? (S/N): ")

    if resposta != 'S':
        break  # quebra do loop

# mensagem final para o usuario

print('-' * 60)

print('O valor total do seu pedido é de: R$', total)

print('Volte sempre! :D')
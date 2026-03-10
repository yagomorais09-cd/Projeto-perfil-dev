import os


def menu():
    print('\n---Menu Principal---\n 1-Administrador\n 2-Operador\n 0-Sair')
    opcao_menu = input('Escolha a opção desejada:\n')
    while opcao_menu not in ('1', '2', '0'):
        print('Opção inválida!!! Digite novamente')
        opcao_menu = input('Escolha novamente uma opção:\n')
    return opcao_menu


def menu_administrador():
    print('\n---Menu do Administrador---\n 1-Adicionar produtos\n 2-Listar produtos\n 3-Alterar produto\n 4-Apagar produto\n 0-Voltar')
    opcao_admin = input('Digite a opção desejada: ')
    while opcao_admin not in ('1', '2', '3', '4', '0'):
        print('Opção inválida!!! Digite novamente')
        opcao_admin = input('Escolha novamente uma opção:\n')
    return opcao_admin


def menu_operador():
    print('\n---Menu do Operador---\n 1-Realizar Venda\n 2-Listar Produtos\n 0-Voltar')
    opcao_operador = input('Digite a opção desejada: ')
    while opcao_operador not in ('1', '2', '0'):
        print('Opção inválida!!! Digite novamente')
        opcao_operador = input('Escolha novamente uma opção:\n')
    return opcao_operador


def obter_lista_produtos():
    lista_produtos = []
    if os.path.exists('produtos.txt'):
        with open('produtos.txt', 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                partes = linha.strip().split(';')
                if len(partes) == 4:
                    lista_produtos.append(partes)
    return lista_produtos


def salvar_produto(lista_produtos):
    with open('produtos.txt', 'w', encoding='utf-8') as arquivo:
        for produto_item in lista_produtos:
            if not produto_item[2].startswith('R$'):
                produto_item[2] = 'R$' + produto_item[2].replace('.', ',')
            else:
                produto_item[2] = produto_item[2].replace('.', ',')
            arquivo.write(';'.join(produto_item) + '\n')


def proximo_codigo():
    produtos_atuais = obter_lista_produtos()
    codigos_existentes = []
    for p in produtos_atuais:
        if p[0].isdigit():
            codigos_existentes.append(int(p[0]))

    if not codigos_existentes:
        return '100'
    else:
        codigos_existentes.sort()
        proximo_codigo = 100
        for codigo in codigos_existentes:
            if codigo == proximo_codigo:
                proximo_codigo += 1
            elif codigo > proximo_codigo:
                return str(proximo_codigo)
        return str(max(codigos_existentes) + 1)


def cadastrar():
    print("\n--- CADASTRO DE NOVO PRODUTO ---")
    
    confirmar_cadastro = 0
    while confirmar_cadastro == 0:
        codigo = proximo_codigo()
        print(f"Código para o novo produto: {codigo}")

        nome_produto = input('Digite o nome do produto:\n').strip()
        while not nome_produto:
            print("Insira um nome válido!")
            nome_produto = input('Digite o nome do produto:\n').strip()

        valor_str = input(f"Digite o valor para o produto '{nome_produto}' (use ponto para centavos, ex: 10.50):\n").strip()
        while not valor_str or not valor_str.replace('.', '', 1).isdigit():
            print("Insira um valor numérico válido (ex: 10.50)!")
            valor_str = input(f"Digite o valor para o produto '{nome_produto}' (use ponto para centavos, ex: 10.50):\n").strip()
        
        quantidade_str = input(f"Digite a quantidade inicial em estoque para '{nome_produto}':\n").strip()
        while not quantidade_str.isdigit() or int(quantidade_str) < 0:
            print("Insira uma quantidade válida (número inteiro não negativo)!")
            quantidade_str = input(f"Digite a quantidade inicial em estoque para '{nome_produto}':\n").strip()
        
        quantidade = quantidade_str
        valor_formatado = f"{float(valor_str):.2f}".replace('.', ',')

        print(f"\nConfirma o cadastro deste produto?")
        print(f"Código: {codigo} | Nome: {nome_produto} | Valor: R${valor_formatado} | Estoque: {quantidade}")
        confirmacao = input("Digite 1 para Sim, 2 para Não:\n").strip()

        while confirmacao not in ('1', '2'):
            print("Opção inválida!!!")
            confirmacao = input("Digite 1 para Sim, 2 para Não:\n").strip()

        if confirmacao == '1':
            lista_produtos = obter_lista_produtos()
            lista_produtos.append([codigo, nome_produto, f"R${valor_formatado}", quantidade])
            lista_produtos.sort(key=lambda x: int(x[0]))
            salvar_produto(lista_produtos)
            print(f"Produto '{nome_produto}' (Código: {codigo}) cadastrado com sucesso!")
            confirmar_cadastro = 1
        elif confirmacao == '2':
            print("Cadastro cancelado.")
            confirmar_cadastro = 1


def listar():
    print("\n--- PRODUTOS DISPONÍVEIS ---")
    produtos = obter_lista_produtos()

    if not produtos:
        print("Nenhum produto cadastrado.")
        return

    print("CÓDIGO | NOME                 | VALOR        | ESTOQUE")
    print("-------------------------------------------------------")
    for p in produtos:
        valor_exibicao = p[2].replace('.', ',') if 'R$' in p[2] else f"R${p[2].replace('.', ',')}"
        print(f"{p[0]:<6} | {p[1]:<20} | {valor_exibicao:<12} | {p[3]:<7}")
    print("-------------------------------------------------------")


def obter_codigo(tipo_acao):
    produtos = obter_lista_produtos()
    if not produtos:
        print("Nenhum produto cadastrado para esta operação.")
        return None, []

    codigos_existentes = [p[0] for p in produtos]

    print(f"\n--- {tipo_acao.upper()} PRODUTO ---")
    codigo_para_acao = input(f"Digite o código do produto que deseja {tipo_acao}: ").strip()
    while codigo_para_acao not in codigos_existentes:
        print("Código inválido ou produto não encontrado. Tente novamente.")
        codigo_para_acao = input(f"Digite o código do produto que deseja {tipo_acao}: ").strip()
    return codigo_para_acao, produtos


def entrada_alterar(valor_atual, nome_campo, eh_numerico=0, eh_inteiro=0):
    prompt = f"Novo {nome_campo} ({valor_atual}): "
    novo_valor = input(prompt).strip()
    
    if not novo_valor:
        return valor_atual

    if eh_numerico == 1:
        if nome_campo == "valor" and novo_valor.startswith('R$'):
            valor_verificacao = novo_valor[2:].replace(',', '.', 1)
        else:
            valor_verificacao = novo_valor.replace('.', '', 1)

        loop_valido = 0
        while loop_valido == 0:
            if valor_verificacao.isdigit():
                if eh_inteiro == 1:
                    if novo_valor.isdigit() and int(novo_valor) >= 0:
                        loop_valido = 1
                    else:
                        print(f"Insira um {nome_campo} inteiro não negativo válido!")
                        novo_valor = input(prompt).strip()
                        if nome_campo == "valor" and novo_valor.startswith('R$'):
                            valor_verificacao = novo_valor[2:].replace(',', '.', 1)
                        else:
                            valor_verificacao = novo_valor.replace('.', '', 1)
                else:
                    loop_valido = 1
            else:
                print(f"Insira um {nome_campo} numérico válido!")
                novo_valor = input(prompt).strip()
                if nome_campo == "valor" and novo_valor.startswith('R$'):
                    valor_verificacao = novo_valor[2:].replace(',', '.', 1)
                else:
                    valor_verificacao = novo_valor.replace('.', '', 1)
        
        if nome_campo == "valor":
            return f"R${float(novo_valor.replace(',', '.')):.2f}".replace('.', ',')
        else:
            return novo_valor
    else:
        while not novo_valor:
            print(f"Insira um {nome_campo} válido!")
            novo_valor = input(prompt).strip()
        return novo_valor


def alterar_produto():
    codigo_para_alterar, produtos = obter_codigo("alterar")
    if codigo_para_alterar is None:
        return

    indice_produto = -1
    encontrado = 0
    for i, p in enumerate(produtos):
        if p[0] == codigo_para_alterar:
            indice_produto = i
            encontrado = 1
    
    if encontrado == 0:
        print("Erro: Produto não encontrado para alteração.")
        return

    produto_atual = produtos[indice_produto]
    print(f"\nDetalhes atuais do produto (Código: {produto_atual[0]}):")
    print(f"Nome: {produto_atual[1]}")
    print(f"Valor: {produto_atual[2]}")
    print(f"Estoque: {produto_atual[3]}")

    print("\nDigite as novas informações (deixe em branco para manter o valor atual):")

    novo_nome = entrada_alterar(produto_atual[1], "nome")
    novo_valor = entrada_alterar(produto_atual[2].replace('R$', '').replace(',', '.'), "valor", eh_numerico=1)
    nova_quantidade = entrada_alterar(produto_atual[3], "quantidade em estoque", eh_numerico=1, eh_inteiro=1)

    print(f"\nConfirma a alteração para:")
    print(f"Código: {produto_atual[0]} | Nome: {novo_nome} | Valor: {novo_valor} | Estoque: {nova_quantidade}")
    confirmar_alteracao = input("Digite 1 para Sim, 2 para Não:\n").strip()

    while confirmar_alteracao not in ('1', '2'):
        print("Opção inválida!!!")
        confirmar_alteracao = input("Digite 1 para Sim, 2 para Não:\n").strip()

    if confirmar_alteracao == '1':
        produtos[indice_produto][1] = novo_nome
        produtos[indice_produto][2] = novo_valor
        produtos[indice_produto][3] = nova_quantidade
        salvar_produto(produtos)
        print(f"Produto (Código: {produto_atual[0]}) alterado com sucesso!")
    else:
        print("Alteração cancelada.")


def apagar_produto():
    codigo_para_apagar, produtos = obter_codigo("apagar")
    if codigo_para_apagar is None:
        return

    tamanho_inicial = len(produtos)
    produtos_pos_exclusao = [p for p in produtos if p[0] != codigo_para_apagar]

    if len(produtos_pos_exclusao) < tamanho_inicial:
        print(f"\nConfirma a exclusão do produto com código {codigo_para_apagar}?")
        confirmar_exclusao = input("Digite 1 para Sim, 2 para Não:\n").strip()

        while confirmar_exclusao not in ('1', '2'):
            print("Opção inválida!!!")
            confirmar_exclusao = input("Digite 1 para Sim, 2 para Não:\n").strip()

        if confirmar_exclusao == '1':
            salvar_produto(produtos_pos_exclusao)
            print(f"Produto (Código: {codigo_para_apagar}) apagado com sucesso!")
        else:
            print("Exclusão cancelada.")
    else:
        print("Produto não encontrado para exclusão.")


def obter_produto_por_codigo(codigo, lista_produtos):
    produto_encontrado = None
    for produto_item in lista_produtos:
        if produto_item[0] == codigo:
            produto_encontrado = produto_item
    return produto_encontrado


def realizar_venda():
    print("\n--- REALIZAR VENDA ---")
    produtos_atuais = obter_lista_produtos()
    
    if not produtos_atuais:
        print("Nenhum produto cadastrado no momento. Não é possível realizar vendas.")
        return

    nome_cliente = input("Digite o nome do cliente para este pedido: ").strip()
    while not nome_cliente:
        print("O nome do cliente não pode ser vazio.")
        nome_cliente = input("Digite o nome do cliente para este pedido: ").strip()

    pedido = []
    total_pedido = 0.0
    continuar_adicionando_itens = 's'
    codigo_produto = ''

    print(f"\nIniciando pedido para: {nome_cliente}")

    while continuar_adicionando_itens == 's' and codigo_produto != '0':
        listar()
        codigo_produto = input("Digite o código do produto que deseja adicionar (ou '0' para finalizar o pedido):\n").strip()

        if codigo_produto != '0':
            produto_encontrado = obter_produto_por_codigo(codigo_produto, produtos_atuais)

            if not produto_encontrado:
                print("Código de produto inválido. Tente novamente.")
            else:
                nome_do_produto = produto_encontrado[1]
                preco_unitario_str = produto_encontrado[2].replace('R$', '').replace(',', '.')
                preco_unitario = float(preco_unitario_str)
                estoque_disponivel = int(produto_encontrado[3])

                print(f"Produto selecionado: {nome_do_produto} | Preço: {produto_encontrado[2]} | Estoque: {estoque_disponivel}")

                if estoque_disponivel == 0:
                    print("Produto fora de estoque. Não é possível adicionar ao pedido.")
                else:
                    quantidade_str = input(f"Digite a quantidade de '{nome_do_produto}' desejada (máximo {estoque_disponivel}):\n").strip()
                    loop_quantidade_valida = 0
                    while loop_quantidade_valida == 0:
                        if quantidade_str.isdigit() and int(quantidade_str) > 0 and int(quantidade_str) <= estoque_disponivel:
                            loop_quantidade_valida = 1
                        else:
                            if not quantidade_str.isdigit() or int(quantidade_str) <= 0:
                                print("Quantidade inválida. Digite um número inteiro maior que zero.")
                            else:
                                print(f"Quantidade solicitada maior que o estoque disponível ({estoque_disponivel}). Digite novamente.")
                            quantidade_str = input(f"Digite a quantidade de '{nome_do_produto}' desejada (máximo {estoque_disponivel}):\n").strip()
                    
                    quantidade = int(quantidade_str)
                    subtotal_item = preco_unitario * quantidade

                    pedido.append({
                        'codigo': codigo_produto,
                        'nome': nome_do_produto,
                        'preco_unitario': preco_unitario,
                        'quantidade': quantidade,
                        'subtotal': subtotal_item
                    })
                    total_pedido += subtotal_item
                    
                    print(f"'{nome_do_produto}' adicionado ao pedido. Subtotal do item: R${subtotal_item:.2f}".replace('.', ','))
                    print(f"Total atual do pedido: R${total_pedido:.2f}".replace('.', ','))

                    for i, p in enumerate(produtos_atuais):
                        if p[0] == codigo_produto:
                            produtos_atuais[i][3] = str(estoque_disponivel - quantidade)
                    salvar_produto(produtos_atuais)

                    continuar_adicionando_itens = input("Deseja adicionar mais itens ao pedido? (s/n):\n").strip().lower()
                    while continuar_adicionando_itens not in ('s', 'n'):
                        print("Opção inválida. Digite 's' para sim ou 'n' para não.")
                        continuar_adicionando_itens = input("Deseja adicionar mais itens ao pedido? (s/n):\n").strip().lower()

    if not pedido:
        print("Pedido vazio. Venda cancelada.")
        return

    print("\n--- RESUMO DO PEDIDO ---")
    print(f"Cliente: {nome_cliente}")
    print("---------------------------------------")
    for item in pedido:
        print(f"{item['nome']} (x{item['quantidade']}) - R${item['preco_unitario']:.2f} cada = R${item['subtotal']:.2f}".replace('.', ','))
    print(f"\nTOTAL DO PEDIDO: R${total_pedido:.2f}".replace('.', ','))

    print("\nVenda finalizada com sucesso!")



continuar_sistema = 's'
while continuar_sistema == 's':
        opcao = menu()
        if opcao == '0':
            print('Sistema finalizado.')
            continuar_sistema = 'n'
        elif opcao == '1':
            continuar_admin = 's'
            while continuar_admin == 's':
                opcao_admin_selecionada = menu_administrador()
                if opcao_admin_selecionada == '0':
                    continuar_admin = 'n'
                elif opcao_admin_selecionada == '1':
                    cadastrar()
                elif opcao_admin_selecionada == '2':
                    listar()
                elif opcao_admin_selecionada == '3':
                    alterar_produto()
                elif opcao_admin_selecionada == '4':
                    apagar_produto()
        elif opcao == '2':
            continuar_operador = 's'
            while continuar_operador == 's':
                opcao_operador_selecionada = menu_operador()
                if opcao_operador_selecionada == '0':
                    continuar_operador = 'n'
                elif opcao_operador_selecionada == '1':
                    realizar_venda()
                elif opcao_operador_selecionada == '2':
                    listar()



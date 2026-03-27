from utilitarios import (
    cadastrar_transacao, 
    cadastrar_catego, 
    saldo_total
)

#categorias receitas
categoria_receitas = cadastrar_catego('Receitas')

#categorias despesas
categoria_contas = cadastrar_catego('Contas Fixas')
categoria_viagens = cadastrar_catego('Viagens')
categoria_lazer = cadastrar_catego('Lazer')

#transacoes
cadastrar_transacao(
    descricao = 'Junho/2025',
    valor = 540.0,
    categoria = categoria_receitas
)
 
cadastrar_transacao(
    descricao = 'Julho/2025',
    valor = 1500,
    categoria = categoria_receitas
)

cadastrar_transacao(
    descricao = 'Agosto/2025',
    valor = 1500.0,
    categoria = categoria_receitas
)

cadastrar_transacao(
    descricao = 'Compras',
    valor = -800.0,
    categoria = categoria_lazer
)

cadastrar_transacao(
    descricao = 'Rolê',
    valor = -300.0,
    categoria = categoria_lazer
)

total = saldo_total()
print(f'Saldo total: {total}')

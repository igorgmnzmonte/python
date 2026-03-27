from catego import Categoria
from transacao import Transacao

Lista_Categorias = []
Lista_Transacao = []

def cadastrar_catego(nome):
    nova_categoria = Categoria(nome=nome)
    Lista_Categorias.append(nova_categoria)
    return nova_categoria

def cadastrar_transacao(descricao, valor, categoria):
    nova_transacao = Transacao(
        descricao=descricao,
        valor=valor,
        categoria=categoria
        )
    Lista_Transacao.append(nova_transacao)
    return nova_transacao

def saldo_total():
    total = 0
    for a in Lista_Transacao:
        total += a.valor
    return total
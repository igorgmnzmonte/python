itens = (
    'lapis', 7.50,
    'estojo', 10.50,
    'caneta', 2.50,
    'bolsa', 150
)
print('-' * 40)
print(f'{"LISTAGEM DE PREÇOS:":^40}')
print('-' * 40)
for pos in range(0, len(itens)):
    if pos % 2 == 0:
        print(f'{itens[pos]:.<30}', end='')
    else:
        print(f'\033[31mR${itens[pos]:>5.2f}\033[m')
print('-' * 40)
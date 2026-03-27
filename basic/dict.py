banco = list()
while True:
    d = {
        'nome': f'{str(input('digite seu nome: '))}',
        'idade': f'{int(input('digite sua idade: '))}',
        'peso': f'{float(input('digite seu peso: '))}',
        'altura': f'{float(input('digite sua altura: '))}'
    }
    
    print('-=' * 30)
    print()
    pergunta = str(input(''))
    print()
    print('-=' * 30)
    print()
    banco.append(d.copy())
    if pergunta == 'end':
        break
for e in banco:
    for v in e.values():
        print(v)
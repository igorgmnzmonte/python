pessoas = []
grupo = []
mai = men = 0

while True:
    grupo.append(str(input('nome: ')))
    grupo.append(float(input('peso: ')))
    if len(pessoas) == 0:
        mai = men = grupo[1]
    if grupo[1] > mai:
        mai = grupo[1]
    elif grupo[1] < men:
        men = grupo[1]
    pessoas.append(grupo[:])
    grupo.clear()
    pergunta = input('')
    if pergunta == 'end':
        break
print()
print(pessoas)
print()
print(f'{len(pessoas)} pessoas foram cadastradas')
for p in pessoas:
    if p[1] == mai:
        print(f'o maior peso foi de {p[0]} com {p[1]}kg')
    elif p[1] == men:
        print(f'o menor peso foi de {p[0]} com {p[1]}kg')
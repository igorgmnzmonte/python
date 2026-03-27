from random import choice
quantidade_alunos = (int(input('digite quantos alunos sao: ')))
lista_alunos = []
numero_aluno = 1
for alunos in range(quantidade_alunos):
    print(f'digite o nome do aluno {numero_aluno}')
    lista_alunos.append(str(input('')))
    numero_aluno = numero_aluno + 1
    print(lista_alunos)
aluno_sorteado = choice(lista_alunos)
print(f'o aluno sorteado foi: {aluno_sorteado}')
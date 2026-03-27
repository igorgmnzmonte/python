from random import randint
from time import sleep
from operator import itemgetter
lugar = 1
jogo = {
    'jogador1': randint(1, 6),
    'jogador2': randint(1, 6),
    'jogador3': randint(1, 6),
    'jogador4': randint(1, 6)
}
ranking = dict()
ranking = sorted(jogo.items(), key=itemgetter(1), reverse=True)

print('-=' * 12, 'RANKING', '-=' * 14)
print()
for k, v in ranking:
    print(f'{k} ficou em {lugar}º lugar com {v} pontos')
    lugar += 1
    sleep(1)
print()
print('-=' * 30)
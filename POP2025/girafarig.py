n = int(input())
r = []
cond = True
for i in range(n):
    palavra = input()
    palavra = list(palavra)
    if len(palavra) % 2 == 0:
        for letra in palavra:
            if cond == False:
                r.append('NO')
                break
            cont = palavra.count(letra)
            if cont == 2:
                cond = True
            else:
                cond = False
        if cond == True:
            r.append('YES')
    else:
        for letra in palavra:
            letrai = 0
            cont = palavra.count(letra)
            if cont % 2 == 0:
                continue
            else:
                letrai += 1
        if letrai > 1:
            r.append('NO')
        else:
            r.append('YES')
for re in r:
    print(re)
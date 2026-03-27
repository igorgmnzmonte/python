r = []
n = int(input())
for i in range(n):
    pa, pb, g1, g2 = input().split()
    pa = int(pa)
    pb = int(pb)
    g1 = float(g1)
    g2 = float(g2)
    anos = 0
    while pa <= pb and anos <= 100:
        pa = pa + int(pa * (g1 / 100))
        pb = pb + int(pb * (g2 / 100))
        anos += 1
    if anos > 100:
        r.append('Mais de 1 seculo.')
    else:
        r.append(f'{anos} anos.')
for n in r:
    print(n)
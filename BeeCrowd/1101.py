while True:
    x, y = input().split()
    r = []
    soma = 0
    x = int(x)
    y = int(y)
    m = x
    if x <= 0 or y <= 0:
        break
    if x > y:
        x = y
        y = m
    for num in range(x, y + 1):
        r.append(num)
        soma += num
    r.append(f'Sum={soma}')
    print(*r)
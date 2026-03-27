a = int(input('Digite aqui o valor de a: '))
b = int(input('Digite aqui o valor de b: '))
c = int(input('Digite aqui o valor de c: '))
d = int(input('Digite aqui o valor de d: '))
e = int(input('Digite aqui o valor de e: '))
f = int(input('Digite aqui o valor de f: '))
g = int(input('Digite aqui o valor de g: '))
h = int(input('Digite aqui o valor de h: '))
i = int(input('Digite aqui o valor de i: '))

matriz = [[a, b, c],
          [d, e, f],
          [g, h, i]]

det1 = c * e * g + a * f * h + d * b * i
det2 = a * e * i + b * f * g + c * d * h
Determinante = det1 - det2
print(f'A determinante da matriz 3x3 é {Determinante}!')
from numpy import linspace
import matplotlib.pylab as plt

f = lambda x: 2 * x ** 2 + 5 * x + 4
g = lambda x: x * -5/4

x = linspace (-20, 20, 100)
w = linspace (-20, 20, 100)
plt.figure()
plt.plot(x, f(x), 'r')
plt.plot(w, g(w), 'b')
plt.title('Grafic')
plt.xlabel('X')
plt.ylabel('Y')
plt.show()
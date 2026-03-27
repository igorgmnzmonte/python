import matplotlib.pylab as plt

meses = ['Jan', 'Fev', 'Mar','Abr','Mai','Jun','Jul','Ago','Set','Out','Nov','Dez']

Tmax = [38,39,32,29,26,22,19,15,20,22,25,27]

Tmin = [23,23,22,21,19,16,12,10,16,21,22,22]

plt.plot(meses,Tmax,Tmin)
plt.title('Temperaturas Máximas e Mínimas do Ano')
plt.xlabel('Mês')
plt.ylabel('Temp/°C')
plt.legend(['Tmax','Tmin'])
plt.show()
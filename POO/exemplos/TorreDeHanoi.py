class Pilha:

    def __init__(self):

        self.__itens = []

    def vazia(self):

        return self.__itens == []

    def topo(self):

        if self.vazia():

            return 0

        else:

            return self.__itens[0]

    def empilhar(self, valor):

        self.__itens.insert(0, valor)

    def desempilhar(self):

        if self.vazia():

            return 0

        else:

            return self.__itens.pop(0)

    def get(self):

        return self.__itens

    def imprimir(self):

        if self.vazia():

            return 0

        return f'{self.__itens}'

class TorreHanoi:

    def __init__(self):

        self.__pilha1 = Pilha()

        self.__pilha2 = Pilha()

        self.__pilha3 = Pilha()

        self.__ideal = [0]

    def menu(self):

        print()

        print()

        print('TORRE DE HANOI')

        print()

        print('pilha 1: ', self.__pilha1.imprimir(), end='       ')

        print('pilha 2: ', self.__pilha2.imprimir(), end='       ')

        print('pilha 3: ', self.__pilha3.imprimir(), end='       ')

        print()

        print('-' * 25)

        print()

        print()

        return int(input('Escolha uma torre: '))

    def alvo(self, valor):

        print('-----TORRE DE HANOI-----')

        print()

        print('pilha 1: ', self.__pilha1.imprimir(), end='       ')

        print('pilha 2: ', self.__pilha2.imprimir(), end='       ')

        print('pilha 3: ', self.__pilha3.imprimir(), end='       ')

        print()

        print(f'Valor retirado: {valor}')

        print()

        print('-' * 25)

        return int(input('Escolha o alvo: '))

    def iniciar(self):

        contador = 0

        while self.__pilha2.get() != self.__ideal and self.__pilha3.get() != self.__ideal:

            if len(self.__ideal) == 1:

                self.__ideal.pop()

            print(f'Total de Movimentos: {contador}')

            if self.__pilha1.vazia() and self.__pilha2.vazia() and self.__pilha3.vazia():

                valor = int(input('Quantos valores: '))

                for i in range(valor, 0, -1):

                    self.__pilha1.empilhar(i)

                    self.__ideal.insert(0, i)

            else:

                match self.menu():

                    case 1:

                        if self.__pilha1.vazia():

                            print('Torre vazia, escolha outra!')

                        else:

                            topo = self.__pilha1.topo()

                            alvo = self.alvo(topo)

                            match alvo:

                                case 1:

                                    print('Valor devolvido a torre de origem!')

                                    contador += 1

                                case 2:

                                    if self.__pilha2.vazia() or topo < self.__pilha2.topo():

                                        self.__pilha2.empilhar(self.__pilha1.desempilhar())

                                        contador += 1

                                    else:

                                        print('Não pode empilhar encima de um valor menor!')

                                case 3:

                                    if  self.__pilha3.vazia() or topo < self.__pilha3.topo():

                                        self.__pilha3.empilhar(self.__pilha1.desempilhar())

                                        contador += 1

                                    else:

                                        print('Não pode empilhar encima de um valor menor!')

                                case _:

                                    print('Torre inválida')

                    case 2:

                        if self.__pilha2.vazia():

                            print('Torre vazia, escolha outra!')

                        else:

                            topo = self.__pilha2.topo()

                            alvo = self.alvo(topo)

                            match alvo:

                                case 1:

                                    if  self.__pilha1.vazia() or topo < self.__pilha1.topo():

                                        self.__pilha1.empilhar(self.__pilha2.desempilhar())

                                        contador += 1

                                    else:

                                        print('Não pode empilhar encima de um valor menor!')

                                case 2:

                                    print('Valor devolvido a torre de origem!')

                                    contador += 1

                                case 3:

                                    if  self.__pilha3.vazia() or topo < self.__pilha3.topo():

                                        self.__pilha3.empilhar(self.__pilha2.desempilhar())

                                        contador += 1

                                    else:

                                        print('Não pode empilhar encima de um valor menor!')

                                case _:

                                    print('Torre inválida')

                    case 3:

                        if self.__pilha3.vazia():

                            print('Torre vazia, escolha outra!')

                        else:

                            topo = self.__pilha3.topo()

                            alvo = self.alvo(topo)

                            match alvo:

                                case 1:

                                    if  self.__pilha1.vazia() or topo < self.__pilha1.topo():

                                        self.__pilha1.empilhar(self.__pilha3.desempilhar())

                                        contador += 1

                                    else:

                                        print('Não pode empilhar encima de um valor menor!')

                                case 2:

                                    if  self.__pilha2.vazia() or topo < self.__pilha2.topo():

                                        self.__pilha2.empilhar(self.__pilha3.desempilhar())

                                        contador += 1

                                    else:

                                        print('Não pode empilhar encima de um valor menor!')

                                case 3:

                                    print('Valor devolvido a torre de origem!')

                                    contador += 1

                                case _:

                                    print('Torre inválida')

                    case _:

                        print('Torre inválida')

        print(f'Você venceu com um total de {contador} movimentos! parabéns!')

torre1 = TorreHanoi()
torre1.iniciar()
def helpme():
    from time import sleep
    print('-=' * 7, 'SISTEMA DE AJUDA PYHELP', '=-' * 7)
    a = str(input('Digite aqui o comando: '))
    print('-=' * 25)
    p = print(f'Acessando manual do comando:{a}')
    sleep(1)
    # for i in range(3):
    #     for i in range(1):
    #         print('.', end='')
    #         sleep(1)
    print('-=' * 10, 'Aqui está:', '-=' * 10)
    sleep(1)
    return help(a)
helpme()
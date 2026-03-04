class Conta:
    def __init__(self, saldo):
        self.__saldo = saldo

conta = Conta (1000)
conta.__saldo
print(conta.__saldo)
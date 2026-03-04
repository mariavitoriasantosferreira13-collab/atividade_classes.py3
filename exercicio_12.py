def lin():
    print("_" *40)

#exercício1:
class Pessoa: 
    def __init__(self, nome, idade): 
        self.nome = nome 
        self._idade = idade 
        self.__cpf = "123.456.789-00"

#respostas:
#A) self.nome
#B) self._idade
#C) self.__cpf
#D) O nome

lin()

#exercício2:
class Produto:
    def __init__(self, preco):
        self.preco = preco

produto = Produto(100)
print("Preço inicial:", produto.preco)
produto.preco = -200
print("Novo preço:", produto.preco)

#resposta:
#Porque pode mudar o preço para qualquer outro valor.
lin()

#exercício 3
class Funcionario:
    def __init__(self, salario):
        self._salario = salario

funcionario = Funcionario(2000)
print(funcionario._salario)
 #resposta:
 #A)Não impede
 #B)Apenas protege, mas não impede de ver
lin()



#exercício 4


#resposta:
#A)Dá erro
#B)Porque ele está privado e não tem como ver
lin()

#exercício 5
class Conta:
    def __init__(self, saldo):
        self._saldo = saldo

    def get_saldo(self):
        return self._saldo 
    
    def set_saldo(self, valor):
        if valor >= 0:
            self._saldo = valor
        else:
            print("valor não permitido")

conta = Conta (1000)
conta._saldo
conta.set_saldo(500)
conta.set_saldo(-100)

#resposta:

lin()

#exercício 7
class Conta:
    def __init__(self, saldo):
        self._saldo = saldo
     
    @property
    def saldo(self):
        return self._saldo 
    
    @saldo.setter
    def saldo(self, valor):
        if valor >= 0:
            self._saldo = valor
        else:
            print("valor não permitido")

conta = Conta (1000)
print(conta.saldo)
conta.saldo = -1000

lin()

#exercício 8
class Aluno:
    def __init__(self,nota):
        self.__nota = nota
    
    @property
    def nota(self):
        if self.__nota >= 0 and self.__nota <= 10:
            return("nota válida")
        else:
            return("nota inválida")
nota1 = Aluno(10)
nota1.nota
print(nota1.nota)

lin()

#exercício 9
class Carro:
    def __init__(self, velocidade):
        self.velocidade = velocidade

carro1 = Carro(20)
print("A velocidade do carro é: ", carro1.velocidade)

class Carro:
    def __init__(self, velocidade):
        self._velocidade = velocidade

carro1 = Carro(20)
print("A velocidade do carro é: ", carro1._velocidade)

class Carro:
    def __init__(self, velocidade):
        self.__velocidade = velocidade

    @property
    def velocidade(self):
        return self.__velocidade

carro1 = Carro(20)
print(carro1.__velocidade)




   
class Usuario: 
    def __init__(self, nome, senha): 
        self.nome = nome 
        self.__senha = senha 
    
    @property 
    def senha(self): 
        return self.__senha 
    @senha.setter 
    def senha(self, nova_senha): 
        if len(nova_senha) >= 6: 
            self.__senha = nova_senha 
        else: 
            print("Senha deve ter pelo menos 6 caracteres") 

u1 = Usuario("Carlos", "123456")
u1.senha = "abc" 
u1.senha = "abcdef" 
print(u1.senha)
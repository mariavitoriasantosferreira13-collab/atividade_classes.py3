class Usuario: 
    def __init__(self, nome, senha): 
        self.nome = nome 
        self.__senha = senha
    
    def get_senha(self): 
        return self.__senha 
    
    def set_senha(self, nova_senha): 
        if len(nova_senha) >= 6: 
            self.__senha = nova_senha 
        else: print("Senha deve ter pelo menos 6 caracteres") 
        
u1 = Usuario("Carlos", "123456") 
u1.set_senha("abc") 
u1.set_senha("abcdef") 
print(u1.get_senha())
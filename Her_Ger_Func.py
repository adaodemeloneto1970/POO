class Funcionario():
    def __init__(self,nome,cpf,salario):
        self._nome=nome
        self._cpf = cpf
        self._salario = salario

class Gerente(Funcionario):
    def __init__(self,nome,cpf,salario,senha,qtdefunc):
        Funcionario.__init__(self,nome,cpf,salario)
        self._senha=senha
        self._qtdefunc = qtdefunc
    def valida(self,senha):
        if (self._senha == senha):
            print("acesso permitido")
            return (True)
        else:
            print("acesso proibido")
            return (False)

class Secretaria(Funcionario):
    def __init__(self,nome,cpf,salario,qtdeger):
        super().__init__(nome,cpf,salario)
        self._qtdeger = qtdeger
    

g1 = Gerente("paulo",2233,5000,1234,50)
print(g1._senha)
g1.valida(123)

s1= Secretaria("julia",159,1500,5)
print(s1._qtdeger)

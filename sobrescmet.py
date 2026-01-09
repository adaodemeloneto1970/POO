class Funcionario():
    def __init__(self,nome,cpf,salario):
        self._nome=nome
        self._cpf = cpf
        self._salario = salario
    def mostrabonus(self):
        return self._salario*0.10
        
class Gerente(Funcionario):
    def __init__(self,nome,cpf,salario,senha,qtdefunc):
        Funcionario.__init__(self,nome,cpf,salario)
        self._senha=senha
        self._qtdefunc = qtdefunc
    
    def mostrabonus(self):
        return self._salario*0.10 + self._qtdefunc*0.10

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

    def mostrabonus(self):
        return self._salario*0.10 + self._qtdeger*0.10

class Engenheiro():
    def __init__(self,nome):
        self._nome = nome


class gestaodebonus():
    def __init__(self,totalbonif=0):
            self._totalbonif = totalbonif
    def registra(self,funcionario):
        if (hasattr(funcionario,'mostrabonus')): # mais genérico
        #if (isinstance(funcionario,Funcionario)): 
            self._totalbonif+=funcionario.mostrabonus()
        else:
            print("o objeto {} não implementa a função mostrabonus()".format(self.__class__.__name__))
    @property
    def totalbonif(self):
        return self._totalbonif

f1 = Funcionario("paulo",2233,5000)
g1 = Gerente("paulo",2233,5000,1234,50)
s1= Secretaria("julia",159,5000,5)
e1= Engenheiro("jose")


print(f1.mostrabonus())
print(g1.mostrabonus())
print(s1.mostrabonus())

gestao = gestaodebonus()
gestao.registra(f1)
gestao.registra(g1)
gestao.registra(s1)
gestao.registra(e1)

print(gestao.totalbonif)

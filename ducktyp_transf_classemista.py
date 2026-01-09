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
class ClubeGerentes:
    def __init__(self,nome,funcionarios):
        self._nome=nome
        self._funcionarios=funcionarios

    def __getitem__(self,item):
        return self._funcionarios[item]
    
    def __len__(self):
        return len(self._funcionarios)

    def add_item(self,item):
        self._funcionarios.append(item)

    def listagem(self):
        return self._funcionarios

    def tamanho(self):
        return len(self._funcionarios)


g1 = Gerente("paulo",2233,5000,1234,50)
g2 = Gerente("marcelo",2233,5000,1234,50)
g3 = Gerente("tales",2233,5000,1234,50)
g4 = Gerente("jordo",2233,5000,1234,50)
g5 = Gerente("roboão",2233,5000,1234,50)


lista_gerentes =[g1,g2,g3,g4]

clube = ClubeGerentes('ClubeTop',lista_gerentes)

for g in clube:
    print(g._nome)

print(len(clube))

clube.add_item(g5)

for g in clube:
    print(g._nome)

print(len(clube))

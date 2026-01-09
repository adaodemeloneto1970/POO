class Pessoa():
    _num_pessoas =0
    def __init__(self,idade):
        self.__idade = idade
        Pessoa._num_pessoas+=1
    @staticmethod
    #pode ser chamado pela instância(objeto) ou pela classe sem a 
    #necessidade de passar a referência ao objeto
    def get_num_pessoas():
        return Pessoa._num_pessoas

p1 = Pessoa(20)
p2 = Pessoa(30)
p3 = Pessoa(60)


print(Pessoa.get_num_pessoas())

print(p1.get_num_pessoas())
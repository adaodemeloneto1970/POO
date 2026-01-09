class Pessoa():
    _num_pessoa =0
    def __init__(self,idade):
        self.__idade = idade
        Pessoa._num_pessoa+=1
    def get_num_pessoas(self):
        return Pessoa._num_pessoa

p1 = Pessoa(20)
p2 = Pessoa(30)
p3 = Pessoa(60)


print(Pessoa._num_pessoa)
print(p1._num_pessoa)
print(p1.get_num_pessoas())
print(Pessoa.get_num_pessoas(p1))
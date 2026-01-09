class Pessoa():
    _num_pessoas =0
    def __init__(self,idade):
        self.__idade = idade
        Pessoa._num_pessoas+=1
    @classmethod
    #funciona igual método estático
    def get_num_pessoas(cls):
        return cls._num_pessoas

p1 = Pessoa(20)
p2 = Pessoa(30)
p3 = Pessoa(60)


print(Pessoa.get_num_pessoas())

print(p1.get_num_pessoas())
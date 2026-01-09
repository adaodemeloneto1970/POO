class Pessoa():
    _num_pessoas =0
    __slots__=['__nome','__idade']
    def __init__(self,nome,idade):
        self.__nome = nome
        self.__idade = idade
        Pessoa._num_pessoas+=1
    @classmethod
    #funciona igual método estático
    def get_num_pessoas(cls):
        return cls._num_pessoas

p1 = object.__new__(Pessoa)
p1.__init__("adao",20)
print(p1.get_num_pessoas())
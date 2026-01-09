class Pessoa():
    _num_pessoas =0
    def __init__(self,nome,idade):
        self.__nome = nome
        self.__idade = idade
        Pessoa._num_pessoas+=1
    @classmethod
    #funciona igual método estático
    def get_num_pessoas(cls):
        return cls._num_pessoas

p1 = Pessoa("adao",20)

print(dir (p1))

#criei o atributo direto na instância, não se deseja isso
p1.sexo="M"
print("----------------------------------")
print(dir (p1))



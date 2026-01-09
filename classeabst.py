from abc import ABC        
from collections.abc import MutableSequence
import abc
class ClubeSecretaria(MutableSequence):
    def __delitem__(self,item):
        print('deleta')

    def __getitem__(self,item):
        print('coleta')
    
    def __len__(self,item):
        print('len')
    
    def __setitem__(self,item):
        print('seta')

    def insert(self,item):
        print('inseri')
    
cs = ClubeSecretaria()

class Funcionario (abc.ABC):
    @abc.abstractclassmethod
    def nome(self):
        print("nome")
    
    @abc.abstractclassmethod
    def senha(self):
        print("senha")

class Atendente (Funcionario):
    def nome(self):
        print("nome")
    
    def senha(self):
        print("senha")

a = Atendente()
a.nome()
a.senha()
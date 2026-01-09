class Fratura():
    def __init__(self,nf, tam, nome):
        self.nf = nf #público
        self._tam = tam #protegido
        self.__nome = nome #privado
    def _calculaarea(self):
        return self.nf

f = Fratura("a",100,"adao")

#público
print(f.nf)

#protegido
print(f._tam)

#privado
#erro
#print(f.__nome)

#como acessar atributo privado em python
print(dir(f))
print(f._Fratura__nome)

print(f._calculaarea())
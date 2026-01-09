class Televisao():
    def __init__(self,marca,ano,canais,preco):
        self.__marca = marca
        self.__ano = ano
        self.canais = canais
        self.preco = preco
        #atributo privado (não consigo imprimir, consigo fazer atribuição)
        #so deve ser usado através de um método da classe
        self.__ligada = False

    def aumentar_canais(self,valor):
        self.canais+=valor
        print(f"A tv {self.marca} agora possui {self.canais} canais")
 

    def diminuir_canais(self,valor):
        self.canais-=valor
        print(f"A tv {self.marca} agora possui {self.canais} canais")

    def ver_canais(tv):
        return f" A tv {self.__marca} possui {self.canais} canais"

    def ligar(self):
        self.__ligada = True
        print(f"A tv {self.__marca} --> {self.__ligada}")

    def desligar(self):
        self.__ligada = False
        print(f"A tv {self.marca} --> {self.__ligada}")

    def getLigada(self):
        return(self.__ligada)
    
    def setLigada(self,valor):
        self.__ligada=valor

    def situação(self):
        print(f"A tv {self.__marca} --> {self.__ligada}")

    def getMarca(self):
        return self.__marca.title()
    
    def setMarca(marca):
        self.__marca=marca
    
    #outra maneira de properties
    def getAno(self):
        return self.__ano
    
    def setAno(self,ano):
        self.__ano=ano
    
    ano = property(fget=getAno, fset=setAno)

    #metodo comporta-se como um atribut
    @property
    def marca(self):
        return self.__marca

    @marca.setter
    def marca(self,novamarca):
        self.__marca = novamarca


tv= Televisao("LG",2025,30,1000)

print(tv.marca)

tv.marca='AOC'

print(tv.marca)

print(tv.ano)

tv.ano = 2023

print(tv.ano)



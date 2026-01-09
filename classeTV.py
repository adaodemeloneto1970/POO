class Televisao():
    def __init__(self,marca,ano,canais,preco):
        self.marca = marca
        self.ano = ano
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
        return f" A tv {self.marca} possui {self.canais} canais"

    def ligar(self):
        self.__ligada = True
        print(f"A tv {self.marca} --> {self.__ligada}")

    def desligar(self):
        self.__ligada = False
        print(f"A tv {self.marca} --> {self.__ligada}")

    def getLigada(self):
        return(self.__ligada)
    
    def setLigada(self,valor):
        self.__ligada=valor

    def situação(self):
        print(f"A tv {self.marca} --> {self.__ligada}")

    def getMarca(self):
        return self.marca.title()
    
    def setMarca(marca):
        self.marca=marca

    #não vou conseguir instanciar diretamente
    def __meuprivado(self):
        print("meu método privado")
        return "meu método privado"
    
    def teste(self):
        print(self.__meuprivado())

LG= Televisao("LG",2025,30,1000)
LG.aumentar_canais(10)
LG.diminuir_canais(10)
LG.ligar()
LG.desligar()
#LG.__ligada= True # não muda o valor
LG.situação()
#não funciona
#LG.__meuprivado()
#funciona indiretamente
LG.teste()
print(LG.getMarca())
LG.setLigada(True)
print(LG.getLigada())





class Televisao():
    def __init__(self,marca,ano,canais,preco):
        self.marca = marca
        self.ano = ano
        self.canais = canais
        self.preco = preco

    def aumentar_canais(self,valor):
        self.canais+=valor
        print(f"A tv {self.marca} agora possui {self.canais} canais")
 

    def diminuir_canais(self,valor):
        self.canais-=valor
        print(f"A tv {self.marca} agora possui {self.canais} canais")


    def ver_canais(tv):
        return f" A tv {self.marca} possui {self.canais} canais"

#garbage Collector
TV= Televisao("LG",2025,30,1000)
LG = TV
print(LG)
print(TV)
LG = None
print(LG)
print(TV)

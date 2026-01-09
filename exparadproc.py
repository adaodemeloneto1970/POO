
def cria_tv(ano, marca,preco,canais):
    tv={'ano':ano,'marca':marca,'preco':preco,'canais':canais}
    return tv

t5 = cria_tv(2024,'LG',1000,27)

print(t5)

print(t5.keys())

def aumentar_canais(tv,valor):
    tv['canais']+=valor

def diminuir_canais(tv,valor):
    tv['canais']-=valor

def ver_canais(tv):
    return f" A tv {tv['marca']} possui {tv['canais']} canais"

aumentar_canais(t5,10) 

print(ver_canais(t5))

diminuir_canais(t5,10)

print(ver_canais(t5))

import random

class Pokemon:
    # construtor:
    def __init__(self, especie, level=random.randint(1, 100), nome=None): 
        self.especie = especie
        self.level = level
        if nome:
            self.nome = nome
        else:
            self.nome = especie

    def __str__(self):
        return "{} (level {})".format(self.nome, self.level)


    def atacar(self, pokemon):
        print("{} atacou {}!".format(self, pokemon))


class PokemonEletrico(Pokemon):
    tipo = "eletrico"

    #polimorfismo
    def atacar(self, pokemon):
        print("{} lançou um raio do trovão em {}!".format(self, pokemon))


class PokemonFogo(Pokemon):
    tipo = "fogo"

    def atacar(self, pokemon):
        print("{} lançou uma bola de fogo em {}!".format(self, pokemon))


class PokemonAgua(Pokemon):
    tipo = "agua"

    def atacar(self, pokemon):
        print("{} lançou um jato d'água em {}!".format(self, pokemon))


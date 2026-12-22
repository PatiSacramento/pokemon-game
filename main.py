import pickle

from pokemon import *
from pessoa import *

def escolher_pokemon_inicial(player):
    print("Olá {}! Você poderá escolher agora o Pokemon que irá lhe acompanhar nessa jornada!".format(player))

    pikachu = PokemonEletrico("Pikachu", level = 1)
    charmander = PokemonFogo("Charmander", level = 1)
    squirtle = PokemonAgua("Squirtle", level = 1)

    print("Você possui 3 opções: ")
    print("1 - ", pikachu)
    print("2 - ", charmander)
    print("3 - ", squirtle)


    while True:
        escolha = input("Escolha o seu Pokemon: ")

        if escolha == "1":
            player.capturar(pikachu)
            break
        elif escolha == "2":
            player.capturar(charmander)
            break
        elif escolha == "3":
            player.capturar(squirtle)
            break
        else: 
            print("Escolha inválida")

def salvar_jogo(player):
    try:
        # wb -> permissão para escrever em um arquivo binário
        #pickle -> transforma qualquer objeto do python em bites
        with open("database.db", "wb") as arquivo:
            pickle.dump(player, arquivo)
            print("Jogo salvo com sucesso")
    except Exception as error:
        print("Erro ao salvar jogo")
        print(error)


def carregar_jogo():
    try:
        # rb -> permissão para ler um arquivo binário
        with open("database.db", "rb") as arquivo:
            player = pickle.load(arquivo)
            print("Player carregado: {}".format(player))
            return player
    except Exception as error:
        print("Erro ao carregar jogo")
        return None

if __name__ == "__main__":
    print("Bem-vindo ao game Pokemon RPG de terminal")

    player = carregar_jogo()

    if not player:
        nome = input("Olá, qual é o seu nome?")
        player = Player(nome)
        print("Oi, {}! Esse é um mundo habitado por pokemons. A partir de agora sua missão é se tornar um mestre dos pokemons".format(player))
        print("Capture o máximo de pokemons que conseguir e lute com seus inimigos")
        player.mostrar_dinheiro()

        if player.pokemons:
            print("Já vi que você tem alguns pokemons.")
            player.mostrar_pokemons()
        else:
            print("Você não tem nenhum pokemon, portanto precisa escolher um.")
            escolher_pokemon_inicial(player)

        print("Pronto. Agora que você já possui um pokemon, enfrente seu arqui-rival")
        inimigo1 = Inimigo(nome = "Gary", pokemons = [PokemonAgua("Squirtle", level = 1)])
        player.batalhar(inimigo1)
        salvar_jogo(player)

    while True:
        print("---------------------------")
        print("O que deseja fazer? ")
        print("1 - Explorar o mapa")
        print("2 - Lutar com um inimigo")
        print("3 - Ver Pokeagenda")
        print("0 - Sair do jogo")
        escolha = input("Sua escolha: ")

        if escolha == "0":
            print("Fechando o jogo...")
            break
        elif escolha == "1":
            player.explorar()
            salvar_jogo(player)
        elif escolha == "2":
            inimigo2 = Inimigo()
            player.batalhar(inimigo2)
            salvar_jogo(player)
        elif escolha == "3":
            player.mostrar_pokemons()
        else: 
            print("Escolha inválida") 
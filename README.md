# Pokémon Game

Um RPG de Pokémon jogado no terminal, desenvolvido em Python. Escolha seu primeiro Pokémon, explore o mapa, capture Pokémon selvagens e enfrente outros treinadores.

## Como executar

É necessário ter o Python 3 instalado. O projeto usa apenas módulos da biblioteca padrão, então não é preciso instalar dependências adicionais.

Abra um terminal na pasta do projeto e execute:

```bash
python main.py
```

No Windows, caso o comando `python` não funcione, tente `py main.py`.

## Como jogar

Se não houver um jogo salvo que possa ser carregado, informe seu nome e escolha entre Pikachu, Charmander e Squirtle. Em seguida, você enfrentará Gary na primeira batalha.

No menu principal, digite o número da opção desejada:

- **1 — Explorar o mapa:** você pode encontrar um Pokémon selvagem e tentar capturá-lo.
- **2 — Lutar com um inimigo:** enfrente um treinador gerado pelo jogo. Ao vencer, você ganha dinheiro de acordo com o nível do Pokémon adversário.
- **3 — Ver Pokeagenda:** consulte seus Pokémon.
- **0 — Sair do jogo:** encerre o programa.

Nas batalhas, escolha um dos seus Pokémon pelo número mostrado na lista. Os ataques acontecem em turnos até que um dos Pokémon seja derrotado. O dano varia aleatoriamente.

## Progresso salvo

O jogo salva o jogador no arquivo `database.db` após a primeira batalha e depois de cada exploração ou batalha pelo menu. Ao iniciar, tenta carregar esse arquivo; se não conseguir, começa uma nova partida.

O repositório já contém um `database.db`, que pode ter progresso anterior. Para começar uma partida nova, feche o jogo e renomeie ou remova esse arquivo. Guarde uma cópia se quiser preservar o progresso: o próximo salvamento criará um novo arquivo com o mesmo nome.

O arquivo é criado no diretório em que o comando é executado, por isso execute o jogo na pasta do projeto para encontrar o mesmo progresso. Apesar da extensão `.db`, ele usa o formato `pickle` do Python. Abra apenas arquivos de salvamento de fontes confiáveis.

## Organização do projeto

- `main.py`: inicia o jogo, apresenta os menus e salva ou carrega o progresso.
- `pessoa.py`: define jogadores, inimigos, exploração, capturas e batalhas.
- `pokemon.py`: define os Pokémon, seus atributos e ataques dos tipos elétrico, fogo e água.
- `database.db`: arquivo de progresso salvo.

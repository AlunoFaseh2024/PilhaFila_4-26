# PilhaFila_4-26

Atividade de aquecimento, sobre pilhas e filas em programação

# Pequena documentação

O código foi escrito usando Python 3.13.5.

Para rodar o código, basta abrir o terminal, e usar o comando **python nome_do_arquivo** (**python3 nome_do_arquivo** se você estiver em uma distro Linux), ou usar uma IDE.

## navegador.py

Um simples mecanismo que se utiliza de pilhas para gerenciar as funções de voltar e avançar de um navegador.

As pilhas são criadas antes de serem usadas, e se estiverem vazias, são apagadas. O código verifica se essas pilhas existêm, e caso existam, dão mais opções para o usuário. Caso não existam, o usuário só tem a opção de ir até um endereço ou fazer uma pesquisa.

## hospital.py

Um gerenciador de fila para um hospital.

Filas podem ser bastante chatas, especialmente se forem longas, imagina isso e ainda ter que ficar em pé na fila e também estar doente? O código proposto tem a finalidade de gerar uma senha para o paciênte, que pode pegar a senha e ficar aguardando sentado até ser chamado.

O código funciona de maneira simples, primeiro, como a fila está vazia, só há a opção de pegar uma senha, quando alguém pegou uma senha, essa senha fica salva em uma variável que atua como fila. Quando alguém é chamado, a senha desse paciênte é mandada para outra fila, a de histórico, que mostra quais senhas já foram chamadas.


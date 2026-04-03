# declarar variáveis
voltar = []
avancar = []
atual = "Página inicial do navegador"

# loop infinito
while True:
  
        # tela do usuário
        # barra de endereço
        print("-------------------------------------------------")
        print("Você está em: " + atual)
        print("-------------------------------------------------")
        atual = "Página inicial do navegador"
        
        # inputs
        print("Digite a sua pesquisa")
        
        # mostra a opção se tiver algo na pilha de voltar e o usuário selecionar a opção 1
        if voltar:
                print("Digite 1 para voltar")
        
        # mostra a opção se tiver algo na pilha de avancar e o usuário selecionar a opção 2
        if avancar:
                print("Digite 2 para avançar")
        
        endereco = input()
        
        # filtra comando do usuário
        
        # se escolher a opção 1 e voltar não estiver vazia
        if endereco == "1" and voltar:
                endereco = voltar.pop()
                avancar.append(endereco)
                # se voltar não estiver vazio, atual recebe o valor da endereço
                if voltar:
                        atual = endereco
        
        # se escolher a opção 1 e avançar não estiver vazia
        elif endereco == "2" and avancar:
                endereco = avancar.pop()
                voltar.append(endereco)
                atual = endereco
        
        # caso seja uma pesquisa        
        else:
                voltar.append(endereco)
                atual = endereco


        # debug das pilhas, visualize elas descomentando o código abaixo
        #print("Pilha de voltar:", voltar)
        #print("-------------------------------------------------")
        #print("Pilha de avançar:", avancar)
        #print("-------------------------------------------------")
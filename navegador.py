# declarar variáveis
existeVoltar = False
existeAvancar = False
atual = "Página inicial do navegador"

# loop infinito
while True:
  
        # tela do usuário
        # barra de endereço
        print("-------------------------------------------------")
        print("Você está em: " + atual)
        print("-------------------------------------------------")
        atual = "Página inicial do navegador"
        
        # se voltar existir e estiver vazio, ela é deletada
        if existeVoltar == True:
                if not voltar:
                        del voltar
                        existeVoltar = False
        
        # se avancar existir e estiver vazio, ela é deletada
        if existeAvancar == True:
                if not voltar:
                        del avancar
                        existeAvancar = False
        # inputs
        print("Digite a sua pesquisa")
        
        # mostra a opção se tiver algo na pilha de voltar e o usuário selecionar a opção 1
        if existeVoltar:
                print("Digite 1 para voltar")
        
        # mostra a opção se tiver algo na pilha de avancar e o usuário selecionar a opção 2
        if existeAvancar:
                print("Digite 2 para avançar")
        
        endereco = input()
        
        # filtra comando do usuário
     
        
        # se escolher a opção 1 e voltar não estiver vazia
        if endereco == "1" and existeVoltar == True:
                
                # cria a pilha de avancar antes dela ser usada
                if existeAvancar == False:
                        avancar = []
                        existeAvancar = True
        
                endereco = voltar.pop()
                avancar.append(endereco)
                # se voltar não estiver vazio, atual recebe o valor da endereço
                if voltar:
                        atual = endereco
        
        # se escolher a opção 1 e avançar não estiver vazia
        elif endereco == "2" and existeAvancar == True:
                endereco = avancar.pop()
                voltar.append(endereco)
                atual = endereco
        
        # caso seja uma pesquisa        
        else:
                # cria a pilha de voltar
                if existeVoltar == False:
                        voltar = []
                        existeVoltar = True
                        
                voltar.append(endereco)
                atual = endereco


        # debug das pilhas, visualize elas descomentando o código abaixo
        #print("Pilha de voltar:", voltar)
        #print("-------------------------------------------------")
        #print("Pilha de avançar:", avancar)
        #print("-------------------------------------------------")
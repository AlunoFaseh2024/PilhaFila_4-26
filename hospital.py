# declaração de variáveis
fila = []
resposta = ""
contador = 0
numero = 0
historico = []

# loop infinito
while True:
        # seletor de opções
        print()
        print("O que você deseja?")
        print("1 - Pegar uma senha para a fila")
        
        # se tiver alguém na fila, isso será mostrado
        if fila:
                print("2 - Chamar alguém da fila")
         
         # se tiver alguém que já foi chamado, isso será mostrado
        if historico:
                print("3 - Ver histórico de senhas chamadas")
                
        resposta = input()
        
        # filtra resposta da opção escolida
        if resposta == "1":
                # soma um no contador que gera as senhas, e adiciona a senha na fila
                contador += 1
                fila.append(contador)
                print()
                print("--------------------")
                print("A sua senha é", contador)
                print("--------------------")
                
        # se o usuário tentar selecionar a opção 2 com a fila vazia
        elif resposta == "2" and not fila:
                
                print()
                print("Ops... A fila está vazia, espere alguém entrar nela")
                print("---------------------------------------------------")
        
        # se fila estiver com pelo menos 1 elemento e o usuário selecionar a opção 2
        elif resposta == "2" and fila:
                # remove o primeiro elemento da fila e salva ele no histórico
                numero = fila.pop(0)
                historico.append(numero)
                print()
                print("------------------------")
                print("Chamando número:", numero)
                print("------------------------")
                
        # se o histórico tiver pelo menos 1 item e o usuário selecionar a opção dele
        elif resposta == "3" and historico:
                print()
                print("--------------------------------------------")
                print("Aqui está o histórico de senhas já chamadas:")
                print(historico,"<-- Último a ser chamado")
        
        # se o usuário digitar qualquer outra coisa
        else:
                print()
                print("Opção não disṕonível no momento!")
                print("--------------------------------")
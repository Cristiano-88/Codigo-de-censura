#Sistema de lista negra para censurar palavras.

#Passo 1: Pedir para o usuario escrever uma mensagem e armazenar em uma variavel
#Passo 2: Identificar palavras "proibidas"na mensagem
#Passo 3: barrar a mensagem proibida de ser exibida

#Area do passo 1

mensagem = str(input('Digite sua mensagem aqui: '))

#Area do passo 2

lista_negra = ["abacaxi","limão","cachorro","gato"]

form = mensagem.lower()

bloqueado = False

for censura in lista_negra:
    if censura in form:
        print("uma das palavras é inapropriada, seu texto foi bloqueado!")
        bloqueado = True
        break
if not bloqueado:
    print(mensagem)


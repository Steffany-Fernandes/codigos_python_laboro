#Escrever um algoritmo que leia um conjunto de números inteiros você deverá exibir somente os número ímpares. A leitura do valor 0 (zero) indica que o código terminou. 


#Forma 1 - Contador 

while True:
    numero = int(input("Digite um número: "))
    if numero % 2 != 0:
        print("Seu número é: ", numero)
    
    if numero == 0:
        print("Sair")
        break
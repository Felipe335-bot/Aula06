# ESTRUTURA FOR

for n in range(5):
    print('OLÁ MUNDO')


# EXEMPLO DE CONTAGEM
    
    for num in range(10):
        print(num)
    
# exemplo -contagem de 10 a 20 com pulo.
#primeiro numero inicial segundo o numero final menos 1, e o ultimo e o pulo!
        
for i in range(10, 101, 5):
    print(i)

# Usuario escolhe 
    
inicio = int(input('informe o inicio: '))
fim = int(input('informe o final: '))

for n in range(inicio, fim):
    print(n)


#numerando com a variavel do intervalo
    
for num in range(3):
    print(f'pessoa {num + 1}: ')
    nome = str(input('iforme o nome: '))
    print(f'O nome é {nome}: ')


#variavel comuladora
    
total = 0
for n in range(5):
    numero = float(input('informe o valor da venda: '))
    total = total + numero

print(f'o total é {total:.2f}.') 


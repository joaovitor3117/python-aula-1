nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
print(nome)

if idade > 17:
    print ("você pode entrar na festa")
else:
    print ("você não pode entrar na festa")

with open("base_dados.csv", "a") as arquivo:
    arquivo.write(f"seja bem vindo(a) {nome}.\n")
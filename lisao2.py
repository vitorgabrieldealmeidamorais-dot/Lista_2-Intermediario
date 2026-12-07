#11.  A  Tabuada  Mágica:  Peça  ao  usuário  para  digitar  um  número  inteiro.  Use  um  laço 
 #for  com  range(1,  11)  para  imprimir  a  tabuada  completa  desse  número  (ex:  5  x  1  =  5  até 
 #5 x 10 = 50)

digitar = int(input("Digite um número inteiro para ver sua tabuada: "))
for i in range(1, 11):
    resultado = digitar * i
    print(f"{digitar} x {i} = {resultado}")


 #12.  O  Cofre  Persistente:  Crie  uma  senha  secreta  (ex:  "dragao123").  Use  um  laço  while 
 #que  peça  a  senha  ao  usuário  repetidamente.  Enquanto  ele  errar,  mostre  "Senha 
 #incorreta, tente novamente!". Quando acertar, encerre o loop e mostre "Cofre Aberto!"
 
senha_secreta = "dragao123"
while True:
    senha_digitada = input("Digite a senha do cofre: ")
    senha_secreta = "dragao123"
    if senha_digitada == senha_secreta:
        print("Cofre Aberto!")
        break
    else:
        print("Senha incorreta, tente novamente!")

 #13.  Contagem  Regressiva  da  NASA:  Use  o  for  com  passo  negativo  para  fazer  uma 
 #contagem regressiva de 10 até 0. Quando chegar no 0, imprima "DECOLAR! 🚀"

for i in range(10, -1, -1):
    print(i)
print("DECOLAR! 🚀")

 #14.  Somador  de  Moedas:  Peça  para  o  usuário  digitar  quantas  moedas  encontrou  em  5 
 #baús  diferentes  (usando  um  for  de  5  voltas).  A  cada  volta,  some  o  valor  em  uma 
 #variável total_ouro e, no final, mostre a riqueza acumulada

total_ouro = 0
for i in range(5):
    moedas = int(input(f"Digite a quantidade de moedas encontradas no baú {i + 1}: "))
    total_ouro += moedas
print(f"Riqueza acumulada: {total_ouro}")


 #15.  O  Detector  de  Números  Pares:  Use  um  for  de  1  até  20.  Dentro  do  loop,  use  um  if 
 #com o operador de resto (% 2 == 0) para imprimir na tela apenas os números pares

for i in range(1, 21):
    if i % 2 == 0:
        print(i)


 #16.  A  Barra  de  Stamina  (Energia):  O  herói  começa  com  energia  =  100.  Crie  um  while 
 #que  rode  enquanto  a  energia  for  maior  que  0.  A  cada  volta,  pergunte  se  o  herói  quer 
 #"correr"  (gasta  20  de  energia)  ou  "pular"  (gasta  15  de  energia).  Quando  a  energia
 #acabar, mostre "O herói desmaiou de cansaço!

energia = 100
while energia > 0:
    acao = input("O herói quer 'correr' ou 'pular'? ").lower()
    if acao == "correr":
        energia -= 20
        print(f"O herói correu! Energia restante: {energia}")
    elif acao == "pular":
        energia -= 15
        print(f"O herói pulou! Energia restante: {energia}")
    else:
        print("Ação inválida. Escolha 'correr' ou 'pular'.")


 #17.  Validador  de  Nota  Escolar:  Peça  ao  professor  para  digitar  uma  nota  de  0  a  10. 
 #Enquanto  ele  digitar  um  número  inválido  (menor  que  0  ou  maior  que  10),  o  while  deve 
 #prender o programa pedindo uma nota válida

professor_nota = float(input("Digite uma nota de 0 a 10: "))
while professor_nota < 0 or professor_nota > 10:
    print("Nota inválida! Tente novamente.")
    professor_nota = float(input("Digite uma nota de 0 a 10: "))

 #18.  O  Contador  de  Letras:  Peça  ao  usuário  para  digitar  uma  palavra  (ex: 
 #"abracadabra").  Use  um  for  letra  in  palavra:  para  imprimir  cada  letra  da  palavra  em
 #uma linha separada, contando quantas letras 'a' existem nela

palavra = input("Digite uma palavra: ")
contagem_a = 0
for letra in palavra:
    print(letra)
    if letra == "a":
        contagem_a += 1
print(f"Quantidade de letras 'a': {contagem_a}")


 #19.  A  Escada  de  Asteriscos:  Peça  um  número  N  ao  usuário.  Use  um  laço  for  para 
 #desenhar  uma  escada  no  terminal  usando  o  símbolo  *  (ex:  se  digitar  4,  imprime  *  na 
 #linha 1, ** na linha 2, *** na linha 3, **** na linha 4)

N = int(input("Digite um número: "))
for i in range(1, N + 1):
    print("*" * i)

#20.  O  Caixa  de  Supermercado:  Crie  um  programa  que  pede  o  preço  de  vários 
 #produtos  usando  while.  O  caixa  continua  somando  os  preços  até  que  o  operador  digite 
 #0 (zero). Quando digitar 0, o loop para e mostra o valor total da compra


produto_preco = float(input("Digite o preço do produto (ou 0 para finalizar): "))
total_compra = 0

while produto_preco != 0:
    total_compra += produto_preco
    produto_preco = float(input("Digite o preço do produto (ou 0 para finalizar): "))

print(f"Valor total da compra: R$ {total_compra:.2f}")


 #21.  Batalha  de  Turnos  (Herói  vs.  Goblin):  O  Herói  tem  100  de  vida  e  o  Goblin  tem  80. 
 #Crie  um  loop  while  que  dure  enquanto  ambos  estiverem  vivos  (vida_heroi  >  0  and 
 #vida_goblin  >  0).  A  cada  turno,  peça  para  o  jogador  escolher:  1-Atacar  (tira  15  do 
 #Goblin)  ou  2-Curar  (recupera  10  do  Herói).  O  Goblin  sempre  contra-ataca  tirando  12 
 #de vida. Mostre quem venceu no final!
vida_heroi = 100
vida_goblin = 80
while vida_heroi > 0 and vida_goblin > 0:
    acao = input("Escolha sua ação: 1-Atacar ou 2-Curar: ")
    if acao == "1":
        vida_goblin -= 15
        print(f"Você atacou o Goblin! Vida do Goblin: {vida_goblin}")
    elif acao == "2":
        vida_heroi += 10
        print(f"Você se curou! Vida do Herói: {vida_heroi}")
    else:
        print("Ação inválida! Tente novamente.")

    if vida_goblin > 0:
        vida_heroi -= 12
        print(f"O Goblin contra-atacou! Vida do Herói: {vida_heroi}")


 #22.  O  Limite  de  Tentativas  (Segurança  Bancária):  Melhore  o  exercício  do  Cofre  (nº  12). 
 #Agora  o  usuário  tem  no  máximo  3  tentativas  para  acertar  a  senha.  Se  errar  as  3  vezes, 
 #o laço para e imprime "Cartão Bloqueado! Chamando os guardas!"

 cartao_tentativas = 3
while cartao_tentativas > 0:
    senha_digitada = input("Digite a senha do cofre: ")
    if senha_digitada == senha_secreta:
        print("Cofre Aberto!")
        break
    else:
        cartao_tentativas -= 1
        if cartao_tentativas > 0:
            print(f"Senha incorreta! Você tem {cartao_tentativas} tentativas restantes.")
        else:
            print("Cartão Bloqueado! Chamando os guardas!")
        
 
 #23.  Adivinhe  o  Número  Secreto  (Quente  ou  Frio):  Defina  um  número  secreto  no  código 
 #(ex:  42).  Crie  um  while  onde  o  jogador  tenta  adivinhar.  Se  o  chute  for  maior  que  42, 
 #diga  "Chutou  alto!  Tente  um  menor.".  Se  for  menor,  diga  "Chutou  baixo!  Tente  um 
 #maior.". Conte quantas tentativas ele precisou até acertar!

 definir_numero_secreto = 42
tentativas = 0 
while True:
    chute = int(input("Tente adivinhar o número secreto: "))
    tentativas += 1

    if chute == definir_numero_secreto:
        print(f"Parabéns! Você acertou o número secreto em {tentativas} tentativas.")
        break
    elif chute > definir_numero_secreto:
        print("Chutou alto! Tente um menor.")
    else:
        print("Chutou baixo! Tente um maior.")


 #24.  O  Relógio  Digital  (Laços  Aninhados):  Crie  um  simulador  de  relógio   using   dois
 #laços  for  (um  dentro  do  outro).  O  laço  de  fora  conta  as  horas  de  0  a  2,  e  o  laço  de 
 #dentro conta os minutos de 0 a 59. Imprima no formato 00:01, 00:02... até 02:59

for hora in range(3):  # Horas de 0 a 2
    for minuto in range(60):  # Minutos de 0 a 59
        print(f"{hora:02d}:{minuto:02d}")


 #25.  Caçador  de  Números  Primos:  Peça  um  número  inteiro  ao  usuário.  Use  um  laço  for 
 #para  testar  por  quantos  números  ele  consegue  ser  dividido  com  resto  zero  (%).  Se  ele 
 #tiver exatamente 2 divisores (1 e ele mesmo), imprima "É um Número Primo!

numero = int(input("Digite um número inteiro: "))
divisores = 0

for i in range(1, numero + 1):
    if numero % i == 0:
        divisores += 1

if divisores == 2:
    print("É um Número Primo!")
else:
    print("Não é um Número Primo!")


 #26.  A  Sequência  de  Fibonacci:  A  famosa  sequência  matemática  da  natureza  (0,  1,  1, 
 #2,  3,  5,  8,  13...),  onde  o  próximo  número  é  sempre  a  soma  dos  dois  anteriores.  Peça 
 #um número N e use um for para gerar os primeiros N termos dessa sequência

N = int(input("Digite quantos termos da sequência de Fibonacci você quer ver: "))
a, b = 0, 1

for _ in range(N):
    print(a, end=" ")
    a, b = b, a + b


#27.  O  Elevador  Inteligente:  Um  prédio  tem  10  andares.  O  elevador  começa  no  andar  0. 
 #Crie  um  menu  em  while  perguntando  para  qual  andar  o  usuário  quer  ir  (ou  -1  para 
 #sair).  Use  um  laço  for  interno  para  simular  o  elevador  passando  andar  por  andar 
#  (subindo ou descendo) até chegar no destino escolhido!
andar_atual = 0
while True:
    andar_destino = int(input("Para qual andar você quer ir? (Digite -1 para sair): "))
    if andar_destino == -1:
        print("Saindo do elevador.")
        break
    elif andar_destino < 0 or andar_destino > 10:
        print("Andar inválido! Escolha entre 0 e 10.")
        continue

    if andar_destino > andar_atual:
        for andar in range(andar_atual + 1, andar_destino + 1):
            print(f"Subindo... Andar {andar}")
    elif andar_destino < andar_atual:
        for andar in range(andar_atual - 1, andar_destino - 1, -1):
            print(f"Descendo... Andar {andar}")
    
    andar_atual = andar_destino
    print(f"Chegou ao andar {andar_atual}.")

#28.  Simulador  de  Juros  do  Cofrinho:  O  aluno  guardou  100  moedas  no  banco  mágico 
 #que  rende  10%  ao  mês.  Pergunte  quantos  meses  ele  vai  deixar  o  dinheiro  lá  e  use  um 
 #for para calcular e mostrar o saldo atualizado mês a mês (juros compostos)

quantidade_meses = int(input("Quantos meses você vai deixar o dinheiro no banco mágico? "))
saldo = 100.0

for _ in range(quantidade_meses):
    saldo *= 1.1

print(f"Saldo atualizado: {saldo:.2f} moedas")


#29.  O  Fatorial  Explosivo:  Na  matemática,  o  fatorial  de  5  (5!)  é  5  x  4  x  3  x  2  x  1  =  120. 
 #Peça  um  número  positivo  ao  usuário  e  use  um  laço  (for  ou  while)  para  calcular  e 
 #mostrar o fatorial dele

numero = int(input("Digite um número positivo: "))
fatorial = 1

for i in range(1, numero + 1):
    fatorial *= i

print(f"O fatorial de {numero} é {fatorial}")


 #30.  O  DESAFIO  DO  CHEFÃO  (O  Simulador  de  Fliperama):  Crie  um  sistema  completo 
 #de máquina de fliperama usando while True:. 
 #O jogador começa com 5 fichas
 #A  cada  rodada,  o  menu  pergunta:  1  -  Jogar  Corrida  (custa  1  ficha),  2  -  Jogar 
 #Luta (custa 2 fichas), 3 - Comprar mais fichas, 4 - Sair. 
 #O  sistema  deve  impedir  o  jogador  de  jogar  se  ele  não  tiver  fichas  suficientes 
 #para aquela máquina (if). 
 #Quando  o  jogador  escolher  jogar,  rode  um  mini-loop  for  de  3  segundos 
 #("Jogando...  Fase  1...  Fase  2...  Fase  3!")  antes  de  voltar  ao  menu  principal.  O 
 #programa  só  encerra  se  ele  escolher  4  ou  se  as  fichas  zerarem  e  ele  não 
 #quiser comprar mais!

fichas = 5
while True: 
    print(f"\nVocê tem {fichas} fichas.")
    print("Menu:")
    print("1 - Jogar Corrida (custa 1 ficha)")
    print("2 - Jogar Luta (custa 2 fichas)")
    print("3 - Comprar mais fichas")
    print("4 - Sair")
    
    escolha = input("Escolha uma opção: ")
    
    if escolha == "1":
        if fichas >= 1:
            fichas -= 1
            for fase in range(1, 4):
                print(f"Jogando... Fase {fase}!")
        else:
            print("Você não tem fichas suficientes para jogar Corrida.")
    
    elif escolha == "2":
        if fichas >= 2:
            fichas -= 2
            for fase in range(1, 4):
                print(f"Jogando... Fase {fase}!")
        else:
            print("Você não tem fichas suficientes para jogar Luta.")
    
    elif escolha == "3":
        novas_fichas = int(input("Quantas fichas você quer comprar? "))
        fichas += novas_fichas
        print(f"Você comprou {novas_fichas} fichas. Total de fichas: {fichas}.")
    
    elif escolha == "4":
        print("Saindo do fliperama. Até a próxima!")
        break
    
    else:
        print("Opção inválida! Tente novamente.")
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
 #contagem regressiva de 10 até 0. Quando chegar no 0, imprima "DECOLAR! "

for i in range(10, -1, -1):
    print(i)
print("DECOLAR! 🚀")

 #14.  Somador  de  Moedas:  Peça  para  o  usuário  digitar  quantas  moedas  encontrou  em  5 
 #baús  diferentes  (usando  um  for  de  5  voltas).  A  cada  volta,  some  o  valor  em  uma 
 #variável total_ouro e, no final, mostre a riqueza acumulada

 #15.  O  Detector  de  Números  Pares:  Use  um  for  de  1  até  20.  Dentro  do  loop,  use  um  if 
 #com o operador de resto (% 2 == 0) para imprimir na tela apenas os números pares

 #16.  A  Barra  de  Stamina  (Energia):  O  herói  começa  com  energia  =  100.  Crie  um  while 
 #que  rode  enquanto  a  energia  for  maior  que  0.  A  cada  volta,  pergunte  se  o  herói  quer 
 #"correr"  (gasta  20  de  energia)  ou  "pular"  (gasta  15  de  energia).  Quando  a  energia
 #acabar, mostre "O herói desmaiou de cansaço!"

 #17.  Validador  de  Nota  Escolar:  Peça  ao  professor  para  digitar  uma  nota  de  0  a  10. 
 #Enquanto  ele  digitar  um  número  inválido  (menor  que  0  ou  maior  que  10),  o  while  deve 
 #prender o programa pedindo uma nota válida

 #18.  O  Contador  de  Letras:  Peça  ao  usuário  para  digitar  uma  palavra  (ex: 
 #"abracadabra").  Use  um  for  letra  in  palavra:  para  imprimir  cada  letra  da  palavra  em
 #uma linha separada, contando quantas letras 'a' existem nela

 #19.  A  Escada  de  Asteriscos:  Peça  um  número  N  ao  usuário.  Use  um  laço  for  para 
 #desenhar  uma  escada  no  terminal  usando  o  símbolo  *  (ex:  se  digitar  4,  imprime  *  na 
 #linha 1, ** na linha 2, *** na linha 3, **** na linha 4)
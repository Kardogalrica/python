# Trabalhar com strings
## O que é uma string?

É um tipo de dados, que nos permite trabalhar com uma sequência de caracteres

Exemplo:
``` python
mensagem = 'Olá mundo!'
outra = 'Python é legal!'
```
Acessar caratecres:
``` python
texto = 'Python'

print(texto[0])

# OutPut
# P
```
Maas eu não posso alterar o caracter:
``` python
texto = 'Python'

texto[0] = 'J'

print(texto)

# OutPut
# Erro
```
Como se faria para alterar a primeira letra:
``` python
texto = 'Python'

nova_string= 'j' + texto[1:]

print(nova_string)

# OutPut
# jython
```
E como saber quantos caracteres tem uma string?
``` python
texto = 'Python'

print(len(texto))

# OutPut
# 6
```
**Nota:** ```len()```, conta todos os caracteres incluindo os espaços em branco.

# Indexação
``` python
frase = 'Programação'

# Primeiro caracter
print(frase[0])

# Último caracter
print(frase[len(frase) - 1])

# Indexação negativa para pegar o último caracter
print(frase[-1])

# Indexação negativa para o penultimo caracter
print(frase[-2])
```
# Slicing
| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- |--- |--- |--- |--- |--- |--- |--- |--- |--- |
| p | r | o | g | r | a | m | a | ç | ã | o | 
| -11 | -10 | -9 | -8 | -7 | -6 | -5 | -4 | -3 | -2 | -1 |  

EXemplo se quiser todas as letras desde a posição 0 até 5:
``` python
frase = 'programação'

print(frase[0:5])

# Output
# progr
```
**OU:**
``` python
frase = 'programação'

print(frase[:5])

# Output
# progr
```
Exemplo a partir do index 2 :
``` python
frase = 'programação'

print(frase[2:])

# Output
# ogramação
```
Tambem podes imformar index negativos:
``` python
frase = 'programação'

print(frase[-10:-4])

# Output
# rogram
```
Tmabem podemos imformar o ´passo´, ou seja de quantos em quantos caracteres (funcionando de trás para a frente):
``` python
frase = 'programação'

print(frase[1:8:2])

# Output
# rgaa
```
Index negativo para o passo:
``` python
frase = 'programação'

print(frase[::-1])

# Output
# oãçamargorp
```
String invertida:
``` python
frase = 'programação'

print(frase[::-1])

# Output
# oãçamargorp
```
# Imterpolação e formatação
Criar um string com diversas frases:
``` python
nome = 'Gabriel'
idade = 40

menssagem = nome + ' tem ' + str(idade) + ' anos '

print(menssagem)
```
forma mais recomendada:
``` python
nome = 'Gabriel'
idade = 40

menssagem = f"{nome} tem {idade} anos"

print(menssagem)
```
Com string formatada:
``` python
nome = 'Gabriel'
idade = 40

menssagem = "{} tem {} anos".format(nome,idade)

print(menssagem)
```
Outra forma:
``` python
nome = 'Gabriel'
idade = 40

menssagem = "%s tem %d anos" % (nome, idade)

print(menssagem)
```
# Stings multi linhas
``` python
mensagem = """olá,
Bem vindo ao curso de Python!
Vamos aprender juntos.
"""

nome_completo = '''
Gabriel
Artigas
'''

print(mensagem)
print(nome_completo)
```
# Iterando sobre uma string
``` python
for letra in 'Python':
    print(letra)
```
# Principais métodos de string - I
``` python
texto = 'Python é legal'

# Tudo em Minuscula
print(texto.lower())
print(texto.casefold())

# Tudo em Maiuscula
print(texto.upper())

# Apenas a primeira letra em mauscula
print(texto.capitalize())

# Primeira letra de cada palavra em maiuscula
print(texto.title())

# Remover espaços do inicio e fim da string
print(texto.strip())

# Substituir um bocado do texto por outro
print(texto.replace('legal','útil'))

# transforma o texro em lista
print(texto.split())

data = '18/07/2015'
print(data.split('/'))

# Pegar numa lista de string e juntar tudo numa string
data = ['18', '07', '2015']
print("/".join(data))
```
# Principais métodos de string - II
``` python
texto = 'Curso de Python, vamos aprender Python juntos.'

# Metodo Find
print(texto.find('Python')) # 9
# Inicio na posição 10
print(texto.find('Python', 10)) # 32
# Entre a posição 10 e 25
print(texto.find('Python', 10, 25)) # -1

# Metdodo Count (contas quantas vezes a palavra está numa string)
print(texto.count('Python')) # 2

# Começar com ...
print(texto.startswith('P')) # False
print(texto.startswith('C')) # True

# Termina com...
file = 'arquivo.txt'
print(file.endswith('.txt')) # True
print(file.endswith('.TXT')) # False

# É um número
numero = '123456'
print(numero.isdigit()) # True

numero2 = 'ABC123456'
print(numero2.isdigit()) # False

# Só tem letras?
palavra = 'Python'
print(palavra.isalpha()) # True
print(numero2.isalpha()) # False

# Se for alpha numerica (letras e numeros)
print(numero2.isalnum()) # True
palavra2 = 'Python!'
print(palavra2.isalnum()) # False
```
# Formatação com método format
Podemos ussar o metodo format para inserir valores numa string
``` python
nome = 'Gabriel'
curso = 'Python'

print('Olá, {}, seja bem-vindo ao curso de {}.'.format(nome, curso)) # Olá, Gabriel, seja bem-vindo ao curso de Python.

# Alterar o index
print('Olá, {1}, seja bem-vindo ao curso de {0}.'.format(nome, curso)) # Olá, Python, seja bem-vindo ao curso de Gabriel.

# Repetir mais uma variavel
print('Olá, {0}, seja bem-vindo ao curso de {1}. {0} aproveite o curso.'.format(nome, curso)) # Olá, Gabriel, seja bem-vindo ao curso de Python. Gabriel aproveite o curso.

# Campos nomeados
print('Produto: {nome}, Preço: R$ {preco}'.format(nome='Teclado', preco=79.99)) # Produto: Teclado, Preço: R$ 79.99

# Formatação numérica
print('Valor: R$ {:.2f}'.format(7.894512)) # Valor: R$ 7.89

# Inserir separador de milhar
print('Valor: R$ {:,.2f}'.format(1254237.894512)) # Valor: R$ 1,254,237.89

# Permite defeninir a orientação e texto e a largura minima do texto
print('|{:<15}|'.format('Esquerda')) # |Esquerda       |
print('|{:^15}|'.format('Centro')) # |    Centro     |
print('|{:>15}|'.format('Direita')) # |        Direita|

# Defenir um caracter especifico para preencher o que falta
print('|{:*^15}|'.format('Python')) # |****Python*****
```
# Formatação com método f-strings
``` python
nome = 'Gabriel'
curso = 'Python'

print(f'Olá, {nome}. Seja bem vindo ao curso {curso}') # Olá, Gabriel. Seja bem vindo ao curso Python

# Formatação de valores numéricos
pi = 3.14159265359
print(f'Valor do PI: {pi:.2f}') # Valor do PI: 3.14

# Separador de milhares
valor = 1234567
print(f'R$ {valor:,.2f}') # R$ 1,234,567.00

# formatador de numeros inteiros
numero = 42
print(f"Número decimal: {numero}") # Número decimal: 42
print(f"Número binário: {numero:b}") # Número binário: 101010
print(f"Número hexadecimal: {numero:x}") # Número hexadecimal: 2a
print(f"Número hexadecimal: {numero:X}") # Número hexadecimal: 2A
print(f"Número octal: {numero:o}") # Número octal: 52

# Largura minima do campo que a string vai ocupar
texto = 'Python'
print(f"|{texto:15}|") # |Python         |
print(f"|{texto:<15}|") # |Python         |
print(f"|{texto:^15}|") # |    Python     |
print(f"|{texto:>15}|") # |         Python|
print(f"|{texto:*^15}|") # |****Python*****|
```
# Caracteres de espape com Python
``` text
| Sequência | Significado                        | Exemplo                           |
| --------- | ---------------------------------- | --------------------------------- |
| \n        | Nova linha (line break)            | Quebra para a linha de baixo      |
| \t        | Tabulação (tab)                    | Espaço horizontal                 |
| \\        | Barra invertida (escapar o '\')    | Imprime '\'                       |
| \'        | Aspa simples                       | Útil em strings com aspas simples |
| \"        | Aspa dupla                         | Útil em strings com aspas duplas  |
| \r        | Retorno de carro (carriage return) | Volta ao início da linha          |
| \b        | Backspace (apaga um caractere)     | Nem todos os terminais aplicam    |
| \a        | Alerta sonoro (beep)               | Pouco usado atualmente            |
| \f        | Form feed (avanço de página)       | Raramente usado                   |
| \v        | Tabulação vertical                 | Raramente usado                   |`
```
``` python
print('Linha 1 \nLinha 2')

print('Nome:\tGabriel')

print('Caminho: C:\\Users\\Gabriel\\Desktop')

print('Ele disse: \'olá\'')

print("Ele disse: \"olá\"")

print('ABCDE\r123')

print('Python\b!')

print('\a')

print(r'Caminho: C:\Users\Gabriel\Desktop')
```
# Estilos e cores ANSI
``` txt
Estilos de texto
| Código | Estilo         |
| ------ | -------------- |
| 0      | Reset          |
| 1      | Negrito        |
| 2      | Escurecido     |
| 3      | Itálico        |
| 4      | Sublinhado     |
| 7      | Inverter cores |
| 9      | Tachado        |

Cores de texto (foreground)
| Código | Cor      |
| ------ | -------- |
| 30     | Preto    |
| 31     | Vermelho |
| 32     | Verde    |
| 33     | Amarelo  |
| 34     | Azul     |
| 35     | Magenta  |
| 36     | Ciano    |
| 37     | Branco   |

Cores de fundo (background)
| Código | Cor      |
| ------ | -------- |
| 40     | Preto    |
| 41     | Vermelho |
| 42     | Verde    |
| 43     | Amarelo  |
| 44     | Azul     |
| 45     | Magenta  |
| 46     | Ciano    |
| 47     | Branco   |
```
``` python
print('\033[31mTexto em vermelho\033[0m')

print('\033[42mBanner em Verde\033[0m')

print('\033[1;32mTexto em negrito e verde\033[0m')

print('\033[33;44mTexto em amarelo e fundo azul\033[0m')

print('\033[4mTexto com sublinhado\033[0m')

print('\033[7mInverter Cores\033[0m')

print('\033[1;31;43mTexto em negrito e vermelho e fundo amarelo\033[0m')
```
# Multiplicação de strings
``` python
# Concatenação

resultado = 'olá'+' Gabriel'

print(resultado) # olá Gabriel

# Multiplicação

resultado = 'olá '*3

print(resultado) # olá olá olá 

print('='*50) # ==================================================
```
# Formatar strings numéricas
``` python
custo = 1200
faturamento = 1700
lucro = faturamento - custo
margem = lucro / faturamento

print(f"Custo {custo:,.2f}") # Custo 1,200.00
print(f"Faturamento {faturamento:_.2f}") # Faturamento 1_700.00
print(f"Lucro {lucro:+,.2f}") # Lucro +500.00
print(f"Margem {margem:.2%}") # Margem 29.41%
```
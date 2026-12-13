# Desafio 1
Imagina que você foi contratado para desnvolver um **sistema simples de controlo de entrada** para um parque de diversões. Esse sistema deve verificar a idade da pessoa que deseja entrar e aplicar algumas regras de acordo com a situação.

As regras de entrada sâo:

1. Pessoas com **menos de 12 anos** não podem entrar no parque.
2. Pessoas com **12 a 17 anos** só podem entrar se estiveram acompanhadas de um responsável.
    
    - Caso estejam com um responsável, a entrarda é permitida.
    - Caso não estejam, a entrada é proibida.

3. Pessoas com **18 anos ou mais** podem entrar livremente.

Sua tarefa é criar um programa em Python que :

- Pergunte a idade do visitante
- Verifique as condições acima.
- Exiba a menssaguem correspondente, como por exemplo:

    - "Entrada proibida. Você precisa ter pelo menos 12 anos."
    - "Entrada permitida! Divirta-se"
    - "Entrada permitida apenas com um responsável."
    - "Entrada liberada! Divirta-se!"

## Minha Solução:
``` python
try:
    idade = int(input('Quantos anos têm? '))
except:
    print('A idade precisa de ser um número inteiro')
    idade = int(input('Quantos anos têm? '))

if 12 <= idade <= 17:
    acompanhado = input('Está aconpanhado por alguém? ')

if idade < 12 :
    print('Entrada proibida. Você precisa ter pelo menos 12 anos.')
elif 12 <= idade <= 17:
    if acompanhado == 'sim' :
        print('Entrada permitida! Divirta-se')
    else:
        print('Entrada permitida apenas com um responsável.')
else:
    print('Entrada liberada! Divirta-se!')
```

## Solução:
```` python
idade = int((input('Digite a sua idade: ')))

if idade < 12:
    print('Entrada proibida. Você precisa ter pelo menos 12 anos.')
else:
    if idade < 18:
        responsavel = input('Você está acompanhado de um responsável?(sim/não) ')

        if responsavel == 'sim':
            print('Entrada permitida. Divirta-se!')
        else:
            print('Entrada permitida apenas com responsável.')
    else:
        print('Entrada liberada. Divirta-se!')
```
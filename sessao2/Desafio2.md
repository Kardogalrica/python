# Desafio 2
Imagine que você está criando um **sistema de monotoramento de tráfego** para analisar a velocidade de veículos em uma rodovia.

Sua tarefa é desenvolver um programa em Python que:

1. Peça ao usuário que digite a velocidade de um veículo (em Km/h)
2. Analise o valor informado e exiba uma mensagem de acordo com as seguintes condições:

    - Se a velocidade for **Menor que 40 Km/h,** mostrar: **"Trânsito muito lento".**
    - Se a velocidade estiver entre **40 Km/h e 60 Km/h,** mostrar :**"Velocidade segura"**.
    - Se a velocidade estiver entre **61 Km/h e 80 Km/h,** mostrar:**"Velocidade moderada"**.
    - Se a velocidade for **maior que 80 Km/h,** mostrar:**"Acima do limite de velocidade"**.

**Dica:** use **estruturas condicionais (if, elif e slse)** para verificar os intervalos de velocidade.

## Minha Solução:
``` python
try:
    velocidade = float(input('Indique a velocidade do seu veiculo (Km/h) '))
except:
    print('A velocidade do veiculo deverá ser um numero inteiro ou decimal')
    velocidade = float(input('Indique a velocidade do seu veiculo (Km/h) '))

if velocidade < 40:
    print('Trânsito muito lento')
elif 40 <= velocidade <= 60:
    print('Velocidade segura')
elif 60 <= velocidade <= 80:
    print('Velocidade moderada')
else:
    print('Acima do limite de velocidade')
```

## Solução:
``` python
velocidade = float(input('Digite a velocidade do veículo em Km/h: '))

if velocidade < 40:
    print('Trânsito muito lento')
elif velocidade <= 60:
    print('Velocidade segura')
elif velocidade <= 80:
    print('velocidade moderada')
else:
    print('Acima do limite de velocidade')
```
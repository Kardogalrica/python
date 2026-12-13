# Desafio 3
Você foi contratado para desnvolver uma parte de um sistema da cadastro de usuários.
Nesse sistema, o primeiro passo é velidar se o e-mail informado pelo usuário pode ser aceite.
### Regras do desafio:
1. O Programa deve solicitar ao usuário que digite seu e-mail.
2. O e-mail informado deve ser verificado:
    
    - Ele não pode estar vazio.
    - Ele deve obrigatoriamente conter o caractere **"@"**.

3. Caso o e-mail atenda ás regras, o programa dever exibir a mensagem:

    *E-mail cadastrado com sucesso.*

4. Caso contrário, o programa deve exibir:

    *Erro: E-mail inválido.*

## Minha solução:
``` python
email = input('Digite o seu e-mail ')

if email.strip == '' or email.find('@') == -1:
    print('Erro: E-mail invalido.')
else:
    print('E-mail cadastrado com sucesso ') 
```

## Solução:
``` python
email = input('Digite o seu email: ')

if email and '@' in email:
    print('E-mail cadastrado com sucesso.')
else:
    print('Erro: E-mail invalido.')
```
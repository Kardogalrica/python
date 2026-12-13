# Sistema de aprovação escolar
Você foi contratado para desenvolver um **sistema de aprovação escolar** em Python. Esse sistema deve avaliar o desempenho de um aluno com base em suas notas, atividades extras e participação em aula.

## Regras do sistema:
1. O programa deve solicitar o **nome do aluno**.

2. O programa deve pedir as **notas de três provas** (valores decimais).

3. O programa deve perguntar se o aluno **fez todas as atividades extras** (sim ou não).

4. O programa deve perguntar se o aluno **teve boa participação nas aulas** (sim ou não).

5. O cálculo da **média** deve ser feito somando as três notas e dividindo por 3.

6. Caso o aluno tenha tido **boa participação**, sua média final deve receber um **acréscimo de 0.5 ponto**.

7. O programa deve exibir a **média final formatada com duas casas decimais**.

8. Com base na média e nas informações adicionais, determine a situação do aluno:

    - Se a média for **maior ou igual a 7**, o aluno está **APROVADO**.

    - Se a média for **maior ou igual a 5** e o aluno tiver feito as atividades extras, ele terá direito à **PROVA DE RECUPERAÇÃO**.

    - Caso contrário, o aluno está **REPROVADO**.

## Exemplo de execução:
```
Digite o nome do aluno: Maria
Digite a nota da primeira prova: 6
Digite a nota da segunda prova: 5
Digite a nota da terceira prova: 4
Fez todas as atividades extras? (sim/não): sim
Teve boa participação nas aulas? (sim/não): sim
Maria, sua média final é: 5.83
Você pode fazer a PROVA DE RECUPERAÇÃO
```


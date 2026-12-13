custo = 1200
faturamento = 1700
lucro = faturamento - custo
margem = lucro / faturamento

print(f"Custo {custo:,.2f}") # Custo 1,200.00
print(f"Faturamento {faturamento:_.2f}") # Faturamento 1_700.00
print(f"Lucro {lucro:+,.2f}") # Lucro +500.00
print(f"Margem {margem:.2%}") # Margem 29.41%
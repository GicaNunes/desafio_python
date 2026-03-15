funcionarias = [
    {"nome": "Beatriz", "departamento": "Análise de BI", "salario": 7000},
    {"nome": "Helena", "departamento": "Engenharia de Dados", "salario": 9500},
    {"nome": "Isabela", "departamento": "Ciência de Dados", "salario": 11000},
    {"nome": "Laura", "departamento": "Engenharia de Dados", "salario": 8500},
    {"nome": "Mariana", "departamento": "Engenharia de Software", "salario": 7500}
]

# Filtra apenas quem é de Engenharia de Dados
salarios = [f["salario"] for f in funcionarias if f["departamento"] == "Engenharia de Dados"]

media = sum(salarios) / len(salarios) if salarios else 0
print(f"Salário médio em Engenharia de Dados: R$ {media:.2f}")

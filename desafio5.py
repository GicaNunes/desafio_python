from datetime import datetime

data_entrega = input("Digite a data de entrega (DD/MM/AAAA): ")
data_entrega = datetime.strptime(data_entrega, "%d/%m/%Y")
hoje = datetime.today()

dias_restantes = (data_entrega - hoje).days

if dias_restantes > 0:
    print(f"⏳ Faltam {dias_restantes} dias para a entrega do projeto.")
elif dias_restantes == 0:
    print("O prazo de entrega é HOJE!")
else:
    print(f"O prazo já venceu há {-dias_restantes} dias.")

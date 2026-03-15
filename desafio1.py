def diversidade_genero(total_lideres, lideres_mulheres):
    """
    Calcula a porcentagem de mulheres na liderança e retorna uma classificação.
    Diferencial: adiciona cores na saída para destacar o resultado.
    """
    porcentagem = (lideres_mulheres / total_lideres) * 100

    if porcentagem < 30:
        return f"\033[91m{porcentagem:.2f}% - A empresa está abaixo da meta de diversidade.\033[0m"
    elif 30 <= porcentagem <= 50:
        return f"\033[93m{porcentagem:.2f}% - A empresa está na meta de diversidade.\033[0m"
    else:
        return f"\033[92m{porcentagem:.2f}% - A empresa excedeu a meta de diversidade.\033[0m"


# Exemplo
print(diversidade_genero(10, 1))

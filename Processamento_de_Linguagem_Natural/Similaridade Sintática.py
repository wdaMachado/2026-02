'''
1- Vinicius Mizuguchi Pagani
2- Lucas Ricardo Rigon 
3- Pedro Costa Lyra 
4- William de Araujo Machado
'''

import unicodedata

LEXICO = [
    "Vicinius",
    "Mizuguchi",
    "Pagani",
    "Lucas",
    "Ricardo",
    "Rigon",
    "Pedro",
    "Costa",
    "Lyra",
    "William",
    "Araujo",
    "Machado"
]


def normalizar_texto(texto):

    return texto.lower().strip()

def gerar_ngramas(texto, n=2):

    texto = normalizar_texto(texto)

    if n <= 0:
        raise ValueError("O valor de n deve ser maior que zero.")

    if len(texto) < n:
        return {texto} if texto else set()

    return {
        texto[i:i + n]
        for i in range(len(texto) - n + 1)
    }


def similaridade_dice(palavra1, palavra2, n=2):

    ngramas1 = gerar_ngramas(palavra1, n)
    ngramas2 = gerar_ngramas(palavra2, n)

    if not ngramas1 and not ngramas2:
        return 1.0

    if not ngramas1 or not ngramas2:
        return 0.0

    compartilhados = ngramas1.intersection(ngramas2)

    a = len(ngramas1)
    b = len(ngramas2)
    c = len(compartilhados)

    return (2 * c) / (a + b)


def comparar_com_lexico(palavra, lexico, n=2):

    resultados = []

    for palavra_lexico in lexico:
        similaridade = similaridade_dice(
            palavra,
            palavra_lexico,
            n
        )

        resultados.append(
            (palavra_lexico, similaridade)
        )

    resultados.sort(
        key=lambda resultado: resultado[1],
        reverse=True
    )

    return resultados


def palavras_acima_do_threshold(resultados, threshold):

    return [
        (palavra, similaridade)
        for palavra, similaridade in resultados
        if similaridade >= threshold
    ]


def avaliar_thresholds(palavra, lexico, thresholds, n=2):

    resultados = comparar_com_lexico(
        palavra,
        lexico,
        n
    )

    print(f"\nPalavra consultada: {palavra}")
    print(f"Valor de n: {n}")

    print("\nTodas as similaridades:")

    for palavra_lexico, similaridade in resultados:
        print(
            f"{palavra_lexico:<12} -> "
            f"{similaridade:.4f}"
        )

    print("\nAvaliação dos thresholds:")

    for threshold in thresholds:
        selecionadas = palavras_acima_do_threshold(
            resultados,
            threshold
        )

        print(f"\nThreshold = {threshold:.2f}")

        if selecionadas:
            for palavra_lexico, similaridade in selecionadas:
                print(
                    f"  {palavra_lexico:<12} -> "
                    f"{similaridade:.4f}"
                )
        else:
            print("  Nenhuma palavra encontrada.")


def executar_programa():
    print("=== Similaridade sintática com n-gramas ===")

    palavra_digitada = input(
        "Digite uma palavra: "
    ).strip()

    try:
        n = int(
            input("Informe o valor de n, por exemplo 2: ")
        )
    except ValueError:
        print("Valor inválido. Será utilizado n = 2.")
        n = 2

    thresholds = [
        0.30,
        0.50,
        0.60,
        0.70,
        0.80
    ]

    avaliar_thresholds(
        palavra=palavra_digitada,
        lexico=LEXICO,
        thresholds=thresholds,
        n=n
    )

    resultados = comparar_com_lexico(
        palavra_digitada,
        LEXICO,
        n
    )

    palavra_mais_proxima, maior_similaridade = resultados[0]

    print("\nResultado principal:")
    print(
        f'A palavra mais próxima de "{palavra_digitada}" '
        f'é "{palavra_mais_proxima}", com similaridade '
        f'{maior_similaridade:.4f}.'
    )


if __name__ == "__main__":
    executar_programa()
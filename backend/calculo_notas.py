def calcular_media(notas):
    if not notas:
        return "0.0"

    media = sum(notas) / len(notas)

    # Correção de arredondamento
    return f"{media:.1f}"


def situacao_aluno(media):
    media_numerica = float(media)

    if media_numerica >= 7:
        return "Aprovado"

    if media_numerica >= 5:
        return "Recuperação"

    return "Reprovado"


def gerar_boletim(nome, notas):
    media = calcular_media(notas)

    return {
        "aluno": nome,
        "notas": notas,
        "media": media,
        "situacao": situacao_aluno(media)
    }

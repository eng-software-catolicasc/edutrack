def calcular_media(notas):
    if not notas:
        return 0

    return sum(notas) / len(notas)


def situacao_aluno(media):
    if media >= 7:
        return "Aprovado"

    if media >= 5:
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
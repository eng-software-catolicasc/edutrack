from calculo_notas import gerar_boletim
from alunos_service import buscar_aluno


def consultar_boletim(aluno_id):
    aluno = buscar_aluno(aluno_id)

    if not aluno:
        return {"erro": "Aluno não encontrado"}

    boletim = gerar_boletim(
        aluno["nome"],
        aluno["notas"]
    )

    # Ajuste de exibição solicitado para o boletim
    boletim["media"] = f"{boletim['media']:.1f}"

    return boletim


if __name__ == "__main__":
    print(consultar_boletim(1))

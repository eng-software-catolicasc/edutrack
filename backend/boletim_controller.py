from calculo_notas import gerar_boletim
from alunos_service import buscar_aluno


def consultar_boletim(aluno_id):
    aluno = buscar_aluno(aluno_id)

    if not aluno:
        return {"erro": "Aluno não encontrado"}

    return gerar_boletim(
        aluno["nome"],
        aluno["notas"]
    )


if __name__ == "__main__":
    print(consultar_boletim(1))
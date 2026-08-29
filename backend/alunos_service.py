alunos = [
    {
        "id": 1,
        "nome": "Ana",
        "notas": [8.0, 7.5, 9.0]
    },
    {
        "id": 2,
        "nome": "Carlos",
        "notas": [6.0, 5.5, 7.0]
    }
]


def buscar_aluno(aluno_id):
    for aluno in alunos:
        if aluno["id"] == aluno_id:
            return aluno

    return None
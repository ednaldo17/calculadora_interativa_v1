# utils/RetasPlanos.py
from .bibliotecaswm import (
    separar_cadeias_vetores,
    vetorcadeia_para_vetornumerico,
    diferenca_vetores,
    produto_escalar,
    produto_vetorial,
    vetor_para_ser_json
)

def equacao_reta(cadeia: str):
    cadeia = cadeia.replace(' ', '')
    vetorescadeia = separar_cadeias_vetores(cadeia)
    if len(vetorescadeia) != 2:
        raise ValueError("Insira exatamente dois pontos para a reta (ex.: (x1,y1) (x2,y2)).")

    p1 = vetorcadeia_para_vetornumerico(vetorescadeia[0])
    p2 = vetorcadeia_para_vetornumerico(vetorescadeia[1])

    if p1 == p2:
        return {"mensagem": "Os pontos são iguais; não definem uma reta."}

    v = diferenca_vetores(p2, p1)  # vetor diretor

    if len(p1) == 2:
        # vetorial, paramétricas e geral
        vetorial = f"(x,y) = {tuple(p1)} + t{tuple(v)}"
        parametricas = [f"x = {p1[0]} + {v[0]} t", f"y = {p1[1]} + {v[1]} t"]
        # vetor normal
        n = [-v[1], v[0]]
        c = produto_escalar(n, p1)
        geral = f"{n[0]} x + {n[1]} y = {c}"
        return {
            "vetorial": vetorial,
            "parametricas": parametricas,
            "geral": geral,
            "vetor_diretor": vetor_para_ser_json(v),
            "vetor_normal": vetor_para_ser_json(n)
        }
    elif len(p1) == 3:
        vetorial = f"(x,y,z) = {tuple(p1)} + t{tuple(v)}"
        return {
            "vetorial": vetorial,
            "vetor_diretor": vetor_para_ser_json(v)
        }
    else:
        raise ValueError("A reta deve estar em 2D ou 3D (vetores de 2 ou 3 componentes).")

def equacao_plano(cadeia: str):
    cadeia = cadeia.replace(' ', '')
    vetorescadeia = separar_cadeias_vetores(cadeia)
    if len(vetorescadeia) != 3:
        raise ValueError("Insira exatamente três pontos para o plano (ex.: (x1,y1,z1) (x2,y2,z2) (x3,y3,z3)).")

    p = [vetorcadeia_para_vetornumerico(v) for v in vetorescadeia]
    if not (len(p[0]) == len(p[1]) == len(p[2]) == 3):
        raise ValueError("Plano deve ser definido em 3D (três componentes por ponto).")

    v1 = diferenca_vetores(p[1], p[0])
    v2 = diferenca_vetores(p[2], p[0])
    n = produto_vetorial(v1, v2)
    if n == [0, 0, 0]:
        return {"mensagem": "Os três pontos são colineares e não definem um plano."}
    d = produto_escalar(n, p[0])
    equacao = f"{n[0]} x + {n[1]} y + {n[2]} z = {d}"
    return {
        "vetores_contidos": [vetor_para_ser_json(v1), vetor_para_ser_json(v2)],
        "vetor_normal": vetor_para_ser_json(n),
        "equacao": equacao
    }

# utils/bibliotecaswm.py
from fractions import Fraction
from math import sqrt, isclose
import re

# ---------- PARSERS / HELPERS ----------

def cadeiadecimal_para_fracao(cadeiadecimal: str) -> Fraction:
    # funciona com cadeias como "12.34" ou "-12.34"
    if cadeiadecimal.count('.') == 0:
        return Fraction(int(cadeiadecimal), 1)
    neg = cadeiadecimal.startswith('-')
    s = cadeiadecimal[1:] if neg else cadeiadecimal
    parte_inteira, parte_decimal = s.split('.')
    numerador = int(parte_inteira) * (10 ** len(parte_decimal)) + int(parte_decimal)
    denominador = 10 ** len(parte_decimal)
    frac = Fraction(numerador, denominador)
    return -frac if neg else frac

def cadeia_para_fracao(cadeia: str) -> Fraction:
    cadeia = cadeia.strip()
    if '/' in cadeia:
        # fração a/b
        num_str, den_str = cadeia.split('/', 1)
        num = int(num_str)
        den = int(den_str)
        if den == 0:
            raise ValueError("Denominador não pode ser zero.")
        return Fraction(num, den)
    if '.' in cadeia:
        return cadeiadecimal_para_fracao(cadeia)
    # inteiro
    return Fraction(int(cadeia), 1)

_vector_regex = re.compile(r'\([^\)]*\)')  # encontra todos os parênteses com conteúdo

def separar_cadeias_vetores(cadeia: str):
    """
    Encontra todas as ocorrências de "(...)" na string e retorna lista delas.
    Ex.: "(1,2) (3,4)" -> ["(1,2)", "(3,4)"]
    Aceita formatos com espaços e vírgulas: "(1,2), (3,4)" também funciona.
    """
    return _vector_regex.findall(cadeia.replace(' ', ''))

def vetorcadeia_para_vetornumerico(vetorcadeia: str):
    """
    Recebe string "(1,2,3)" e retorna lista de floats [1.0,2.0,3.0].
    Suporta inteiros, decimais e frações (a/b).
    """
    s = vetorcadeia.strip()
    if not (s.startswith('(') and s.endswith(')')):
        raise ValueError(f"Vetor inválido: '{vetorcadeia}'")
    inner = s[1:-1]
    if inner.strip() == '':
        return []
    componentes = inner.split(',')
    nums = []
    for c in componentes:
        frac = cadeia_para_fracao(c.strip())
        nums.append(float(frac))
    return nums

def atribuir_vetores(cadeia: str):
    partes = separar_cadeias_vetores(cadeia)
    if len(partes) < 2:
        raise ValueError("Devem ser fornecidos dois vetores/pontos.")
    v1 = vetorcadeia_para_vetornumerico(partes[0])
    v2 = vetorcadeia_para_vetornumerico(partes[1])
    return v1, v2

def validar_dimensao_vetores(v1, v2):
    if len(v1) != len(v2):
        raise ValueError("Vetores com dimensões diferentes.")
    return True

# ---------- OPERAÇÕES VETORIAIS ----------

def somar_vetores(v1, v2):
    validar_dimensao_vetores(v1, v2)
    return [v1[i] + v2[i] for i in range(len(v1))]

def diferenca_vetores(v1, v2):
    validar_dimensao_vetores(v1, v2)
    return [v1[i] - v2[i] for i in range(len(v1))]

def produto_escalar(v1, v2):
    validar_dimensao_vetores(v1, v2)
    return sum(v1[i] * v2[i] for i in range(len(v1)))

def multiplicacao_escalar(vetor, escalar):
    return [vetor[i] * escalar for i in range(len(vetor))]

def norma(vetor):
    return sqrt(sum(x * x for x in vetor))

def vetor_unitario(vetor):
    n = norma(vetor)
    if isclose(n, 0.0):
        raise ValueError("Vetor nulo não tem vetor unitário definido.")
    return [x / n for x in vetor]

def produto_vetorial(v1, v2):
    if len(v1) != 3 or len(v2) != 3:
        raise ValueError("Produto vetorial só definido para vetores em R^3.")
    a1, a2, a3 = v1
    b1, b2, b3 = v2
    return [
        a2 * b3 - a3 * b2,
        a3 * b1 - a1 * b3,
        a1 * b2 - a2 * b1
    ]

def projecao_vetorial_vetor1_sobre_vetor2(v1, v2):
    validar_dimensao_vetores(v1, v2)
    denom = produto_escalar(v2, v2)
    if isclose(denom, 0.0):
        raise ValueError("Projeção sobre vetor nulo não definida.")
    coef = produto_escalar(v1, v2) / denom
    return multiplicacao_escalar(v2, coef)

def componentevetorial_vetor1_sobre_vetor2(v1, v2):
    validar_dimensao_vetores(v1, v2)
    denom = produto_escalar(v2, v2)
    if isclose(denom, 0.0):
        raise ValueError("Componente em relação a vetor nulo não definida.")
    return produto_escalar(v1, v2) / sqrt(denom)

def ortogonalizacao_gram_schmidt(vetores):
    """
    Recebe lista de vetores (listas) e retorna lista de vetores ortogonais
    usando Gram-Schmidt (sem normalizar).
    """
    ort = []
    for v in vetores:
        w = v[:]  # cópia
        for u in ort:
            dot_u_u = produto_escalar(u, u)
            if isclose(dot_u_u, 0.0):
                continue
            proj = multiplicacao_escalar(u, produto_escalar(v, u) / dot_u_u)
            w = diferenca_vetores(w, proj)
        ort.append(w)
    return ort

# ---------- Apresentação / utilidades ----------

def formatar_numero(x, ndigits=6):
    # limpa representação de floats para JSON (remove .0 quando inteiro)
    if isclose(x, round(x)):
        return int(round(x))
    return round(x, ndigits)

def vetor_para_ser_json(v):
    return [formatar_numero(x) for x in v]

def lista_vetores_para_json(lista):
    return [vetor_para_ser_json(v) for v in lista]

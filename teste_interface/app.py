# app.py
from flask import Flask, render_template, request, jsonify
from utils.bibliotecaswm import (
    atribuir_vetores,
    vetorcadeia_para_vetornumerico,
    somar_vetores,
    diferenca_vetores,
    produto_escalar,
    produto_vetorial,
    norma,
    vetor_unitario,
    projecao_vetorial_vetor1_sobre_vetor2,
    componentevetorial_vetor1_sobre_vetor2,
    ortogonalizacao_gram_schmidt,
    lista_vetores_para_json,
    vetor_para_ser_json
)
from utils.RetasPlanos import equacao_reta, equacao_plano
import json

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('chatbot.html')

@app.route('/calcular', methods=['POST'])
def calcular():
    data = request.get_json()
    operacao = data.get('operacao')
    dados = data.get('dados', '')

    try:
        if operacao in ['soma', 'subtracao', 'produto_escalar', 'produto_vetorial',
                        'proj_vetorial', 'comp_vetorial']:
            v1, v2 = atribuir_vetores(dados)

            if operacao == 'soma':
                res = somar_vetores(v1, v2)
                return jsonify({"resultado": json.dumps({"tipo": "vetor", "valor": vetor_para_ser_json(res)})})

            if operacao == 'subtracao':
                res = diferenca_vetores(v1, v2)
                return jsonify({"resultado": json.dumps({"tipo": "vetor", "valor": vetor_para_ser_json(res)})})

            if operacao == 'produto_escalar':
                res = produto_escalar(v1, v2)
                return jsonify({"resultado": json.dumps({"tipo": "numero", "valor": res})})

            if operacao == 'produto_vetorial':
                res = produto_vetorial(v1, v2)
                return jsonify({"resultado": json.dumps({"tipo": "vetor", "valor": vetor_para_ser_json(res)})})

            if operacao == 'proj_vetorial':
                res = projecao_vetorial_vetor1_sobre_vetor2(v1, v2)
                return jsonify({"resultado": json.dumps({"tipo": "vetor", "valor": vetor_para_ser_json(res)})})

            if operacao == 'comp_vetorial':
                res = componentevetorial_vetor1_sobre_vetor2(v1, v2)
                return jsonify({"resultado": json.dumps({"tipo": "numero", "valor": res})})

        elif operacao == 'norma':
            v = vetorcadeia_para_vetornumerico(dados)
            res = norma(v)
            return jsonify({"resultado": json.dumps({"tipo": "numero", "valor": res})})

        elif operacao == 'unitario':
            v = vetorcadeia_para_vetornumerico(dados)
            res = vetor_unitario(v)
            return jsonify({"resultado": json.dumps({"tipo": "vetor", "valor": vetor_para_ser_json(res)})})

        elif operacao == 'reta':
            res = equacao_reta(dados)
            return jsonify({"resultado": json.dumps(res)})

        elif operacao == 'plano':
            res = equacao_plano(dados)
            return jsonify({"resultado": json.dumps(res)})

        elif operacao == 'gram_schmidt':
            vetores_cadeia = separar = None
            # usamos o helper diretamente: extrair todas as ocorrências "(...)"
            from utils.bibliotecaswm import separar_cadeias_vetores, vetorcadeia_para_vetornumerico
            vetores_cadeia = separar_cadeias_vetores(dados)
            if len(vetores_cadeia) == 0:
                return jsonify({"resultado": json.dumps({"erro": "Insira ao menos um vetor entre parênteses."})})
            vetores = [vetorcadeia_para_vetornumerico(v) for v in vetores_cadeia]
            ort = ortogonalizacao_gram_schmidt(vetores)
            return jsonify({"resultado": json.dumps({"tipo": "lista_vetores", "valor": lista_vetores_para_json(ort)})})

        else:
            return jsonify({"resultado": json.dumps({"erro": "Operação não reconhecida."})})

    except Exception as e:
        return jsonify({"resultado": json.dumps({"erro": str(e)})})


if __name__ == '__main__':
    app.run(debug=True)

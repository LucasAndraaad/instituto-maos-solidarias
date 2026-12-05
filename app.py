from datetime import datetime
import json
import os
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
DATA_FILE = "doacoes.json"

DADOS_INICIAIS = [
    {
        "id": 1,
        "item": "Arroz",
        "quantidade": 50,
        "data": "2026-12-05",
        "necessidade": "Normal",
        "status": "Disponível",
        "observacoes": "Pacotes de 5kg",
    },
    {
        "id": 2,
        "item": "Feijão",
        "quantidade": 30,
        "data": "2026-12-04",
        "necessidade": "Média",
        "status": "Distribuído",
        "observacoes": "",
    },
    {
        "id": 3,
        "item": "Óleo",
        "quantidade": 20,
        "data": "2026-12-04",
        "necessidade": "Alta",
        "status": "Distribuído",
        "observacoes": "Caixa com 20 unidades",
    },
    {
        "id": 4,
        "item": "Leite",
        "quantidade": 100,
        "data": "2026-12-03",
        "necessidade": "Média",
        "status": "Disponível",
        "observacoes": "Leite integral UHT",
    },
    {
        "id": 5,
        "item": "Cobertores",
        "quantidade": 15,
        "data": "2026-12-03",
        "necessidade": "Normal",
        "status": "Disponível",
        "observacoes": "",
    },
]


def carregar_doacoes():
    if not os.path.exists(DATA_FILE):
        salvar_doacoes(DADOS_INICIAIS)
        return list(DADOS_INICIAIS)
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def salvar_doacoes(doacoes):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(doacoes, f, ensure_ascii=False, indent=2)


def formatar_data_br(data_iso):
    try:
        return datetime.strptime(data_iso, "%Y-%m-%d").strftime("%d/%m/%Y")
    except ValueError:
        return data_iso


app.jinja_env.filters["data_br"] = formatar_data_br


@app.route("/")
def inicio():
    return render_template("inicio.html", pagina_ativa="inicio")


@app.route("/doacoes/nova", methods=["GET", "POST"])
def nova_doacao():
    if request.method == "POST":
        item = request.form.get("item", "").strip()
        quantidade = request.form.get("quantidade", "0").strip()
        data = request.form.get("data", "").strip()
        necessidade = request.form.get("necessidade", "Normal").strip()
        observacoes = request.form.get("observacoes", "").strip()

        if item and data and int(quantidade) > 0:
            doacoes = carregar_doacoes()
            novo_id = max([d["id"] for d in doacoes], default=0) + 1
            nova = {
                "id": novo_id,
                "item": item,
                "quantidade": int(quantidade),
                "data": data,
                "necessidade": necessidade,
                "status": "Disponível",
                "observacoes": observacoes,
            }
            doacoes.insert(0, nova)
            salvar_doacoes(doacoes)
            return redirect(url_for("historico", sucesso="1"))

    hoje = datetime.now().strftime("%Y-%m-%d")
    return render_template(
        "nova_doacao.html", pagina_ativa="doacoes", hoje=hoje
    )


@app.route("/doacoes/historico")
def historico():
    busca = request.args.get("busca", "").strip().lower()
    data_filtro = request.args.get("data", "").strip()
    sucesso = request.args.get("sucesso") == "1"
    pagina = max(int(request.args.get("pagina", 1) or 1), 1)
    por_pagina = 5

    doacoes = carregar_doacoes()

    if busca:
        doacoes = [
            d
            for d in doacoes
            if busca in d["item"].lower()
            or busca in d["status"].lower()
            or busca in d["necessidade"].lower()
        ]

    if data_filtro:
        doacoes = [d for d in doacoes if d["data"] == data_filtro]

    total_itens = len(doacoes)
    total_paginas = max((total_itens + por_pagina - 1) // por_pagina, 1)
    pagina = min(pagina, total_paginas)

    inicio_idx = (pagina - 1) * por_pagina
    fim_idx = inicio_idx + por_pagina
    itens_pagina = doacoes[inicio_idx:fim_idx]

    exibindo_inicio = inicio_idx + 1 if total_itens > 0 else 0
    exibindo_fim = min(fim_idx, total_itens)

    return render_template(
        "historico.html",
        pagina_ativa="doacoes",
        doacoes=itens_pagina,
        busca=request.args.get("busca", ""),
        data_filtro=data_filtro,
        sucesso=sucesso,
        pagina=pagina,
        total_paginas=total_paginas,
        total_itens=total_itens,
        exibindo_inicio=exibindo_inicio,
        exibindo_fim=exibindo_fim,
    )


@app.route("/doacoes/<int:doacao_id>/alternar-status", methods=["POST"])
def alternar_status(doacao_id):
    doacoes = carregar_doacoes()
    for d in doacoes:
        if d["id"] == doacao_id:
            d["status"] = (
                "Distribuído" if d["status"] == "Disponível" else "Disponível"
            )
            break
    salvar_doacoes(doacoes)
    return redirect(url_for("historico"))


@app.route("/doacoes/<int:doacao_id>/excluir", methods=["POST"])
def excluir_doacao(doacao_id):
    doacoes = [d for d in carregar_doacoes() if d["id"] != doacao_id]
    salvar_doacoes(doacoes)
    return redirect(url_for("historico"))


if __name__ == "__main__":
    app.run(debug=True)
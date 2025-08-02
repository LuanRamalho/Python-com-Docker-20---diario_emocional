from flask import Flask, render_template, request, redirect, url_for
from utils import analisar_sentimento, mensagem_motivacional
from database import init_db, salvar_entrada, obter_entradas, obter_entrada_por_id, atualizar_entrada, deletar_entrada
import plotly.graph_objs as go
import plotly.offline as pyo
from datetime import datetime

app = Flask(__name__)
init_db()

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        texto = request.form["texto"]
        data = datetime.now().strftime("%Y-%m-%d")
        emocao = analisar_sentimento(texto)
        salvar_entrada(data, texto, emocao)
        return redirect(url_for("index"))

    entradas = obter_entradas()
    datas = [e["data"] for e in entradas]
    emocao_valores = [e["emocao"] for e in entradas]

    fig = go.Figure([go.Bar(x=datas, y=emocao_valores, marker_color="mediumvioletred")])
    fig.update_layout(title="Gráfico de Humor", xaxis_title="Data", yaxis_title="Emoção", template="plotly_white")
    graph_html = pyo.plot(fig, output_type="div")

    motivacional = mensagem_motivacional(emocao_valores[-1]) if emocao_valores else ""

    return render_template("index.html", entradas=entradas, grafico=graph_html, motivacional=motivacional)

@app.route("/editar/<int:entrada_id>", methods=["GET", "POST"])
def editar(entrada_id):
    entrada = obter_entrada_por_id(entrada_id)
    if request.method == "POST":
        novo_texto = request.form["texto"]
        nova_emocao = analisar_sentimento(novo_texto)
        atualizar_entrada(entrada_id, novo_texto, nova_emocao)
        return redirect(url_for("index"))
    return render_template("editar.html", entrada=entrada)

@app.route("/deletar/<int:entrada_id>")
def deletar(entrada_id):
    deletar_entrada(entrada_id)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")

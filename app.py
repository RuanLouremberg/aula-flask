from flask import Flask, render_template, request, jsonify

app = Flask(__name__)
cartoes = []

# Rota principal: aceita GET (ver o formulário) e POST (enviar o formulário)
@app.route("/", methods=["GET", "POST"])
def inicio():
    if request.method == "POST":
        nome = request.form["nome"]
        jogo = request.form["jogo"]
        nivel = request.form["nivel"]
        cartoes.append({"nome": nome, "jogo": jogo, "nivel": nivel})
        return render_template("resultado.html", nome=nome, jogo=jogo, nivel=nivel)

    # Se não for POST, é GET: só mostra o formulário
    return render_template("formulario.html")



# Mini API: devolve só dados (JSON), sem página
@app.route("/api/ola")
def api_ola():
    nome = request.args.get("nome", "visitante")
    return jsonify({"mensagem": f"Ola, {nome}!"})


@app.route("/api/cartoes")
def buscarCartoes():
    return jsonify(cartoes)


app.run(debug=True)
